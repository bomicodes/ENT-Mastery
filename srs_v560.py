"""v56.0: spaced-repetition flashcards ("Cards").

Every board-style question, image question, tracing question and concept check is a card:
front = the stem (commit to an answer in your head), back = the correct answer, the board pearl and
the core of the explanation. Scheduling is per card and per user, with an Anki-style SM-2 variant:

  new / learning   Again -> 1 min, Hard -> 6 min, Good -> 1 day (graduate), Easy -> 4 days
  review           Again -> lapse: relearn in 10 min, ease -0.20, next interval about 25% of the old one
                   Hard  -> interval x 1.2, ease -0.15
                   Good  -> interval x ease
                   Easy  -> interval x ease x 1.3, ease +0.15
  ease starts at 2.5, floor 1.3; intervals are capped at 180 days and by the exam-date cap below.

Exam date: when set, no interval may push a card past the exam. The cap is about 45% of the days
left, so each card is seen at least once more before the exam, and reviews tighten as it nears.

Answers anywhere on the site feed the same schedule (quality_v540.record_review_answer is wrapped):
a miss is treated as Again, a correct answer as Good, so everything you have studied stays in rotation.

New cards per day are limited (default 20). They are drawn from your weakest domains first, then
interleaved across domains, with questions you have missed always enrolled immediately.
"""
import html
import json
import random
import re
import time
from datetime import datetime, timedelta, timezone

import db

DAY = 86400.0
MIN = 60.0
TZ_NAME = "America/Chicago"
DAY_CUTOFF_HOUR = 4
MAX_INTERVAL = 180.0
RATINGS = {1: "again", 2: "hard", 3: "good", 4: "easy"}


# ------------------------------------------------------------------------------------- storage
def ensure_schema():
    c = db.conn()
    pk = "BIGSERIAL PRIMARY KEY" if db.USE_POSTGRES else "INTEGER PRIMARY KEY AUTOINCREMENT"
    c.execute("""CREATE TABLE IF NOT EXISTS srs_cards (
        user_id INTEGER NOT NULL, card_id TEXT NOT NULL, state TEXT NOT NULL DEFAULT 'new',
        ease REAL DEFAULT 2.5, interval_days REAL DEFAULT 0, due_at REAL DEFAULT 0, reps INTEGER DEFAULT 0,
        lapses INTEGER DEFAULT 0, last_review REAL, relearn_interval REAL DEFAULT 0, introduced_at REAL,
        PRIMARY KEY (user_id, card_id))""")
    c.execute(f"""CREATE TABLE IF NOT EXISTS srs_log (
        id {pk}, user_id INTEGER NOT NULL, card_id TEXT NOT NULL, rating INTEGER, source TEXT,
        was_new INTEGER DEFAULT 0, interval_days REAL, ts REAL)""")
    c.execute("""CREATE TABLE IF NOT EXISTS srs_settings (
        user_id INTEGER PRIMARY KEY, exam_date TEXT, new_per_day INTEGER DEFAULT 20,
        sources TEXT DEFAULT 'fact,check', domains TEXT DEFAULT '', updated_at TEXT)""")
    c.execute("CREATE TABLE IF NOT EXISTS srs_meta (k TEXT PRIMARY KEY, v TEXT)")
    # v100: undo stack for ratings made in a Flashcards session (the card as it was before the rating)
    c.execute(f"""CREATE TABLE IF NOT EXISTS srs_undo (
        id {pk}, user_id INTEGER NOT NULL, card_id TEXT NOT NULL, prev TEXT, ts REAL)""")
    c.commit()
    c.close()


def _rows(sql, params=()):
    c = db.conn()
    try:
        return [dict(r) for r in db._execute(c, sql, params).fetchall()]
    finally:
        c.close()


def _run(sql, params=()):
    c = db.conn()
    try:
        db._execute(c, sql, params)
        c.commit()
    finally:
        c.close()


def _tz():
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo(TZ_NAME)
    except Exception:
        return timezone(timedelta(hours=-6))


def day_start(now=None):
    """Start of the current study day (4 am local) as a unix timestamp."""
    now = now or time.time()
    local = datetime.fromtimestamp(now, _tz())
    start = local.replace(hour=DAY_CUTOFF_HOUR, minute=0, second=0, microsecond=0)
    if local < start:
        start -= timedelta(days=1)
    return start.timestamp()


# ------------------------------------------------------------------------------------- settings
DEFAULT_SETTINGS = {"exam_date": "", "new_per_day": 20, "sources": "fact,check", "domains": ""}
KINDS = ("fact", "check", "board", "image")


def migrate_v580(catalog):
    """Once: switch users still on the old all-vignette default to fact cards, and carry
    any vignette-card progress over to that question's fact card."""
    if _rows("SELECT v FROM srs_meta WHERE k=?", ("v580_fact_cards",)):
        return
    _run("UPDATE srs_settings SET sources=? WHERE sources=?", ("fact,check", "board,image,check"))
    for r in _rows("SELECT * FROM srs_cards WHERE card_id LIKE ?", ("q:%",)):
        fid = "f:" + r["card_id"][2:]
        if fid in catalog.cards and not _card_row(r["user_id"], fid):
            _run("INSERT INTO srs_cards (user_id, card_id, state, ease, interval_days, due_at, reps, lapses, last_review, "
                 "relearn_interval, introduced_at) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                 (r["user_id"], fid, r["state"], r["ease"], r["interval_days"], r["due_at"], r["reps"], r["lapses"],
                  r["last_review"], r["relearn_interval"], r["introduced_at"]))
    _run("INSERT INTO srs_meta (k, v) VALUES (?, ?)", ("v580_fact_cards", str(time.time())))


def get_settings(uid):
    r = _rows("SELECT * FROM srs_settings WHERE user_id=?", (uid,))
    s = dict(DEFAULT_SETTINGS)
    if r:
        for k in s:
            if r[0].get(k) not in (None,):
                s[k] = r[0][k]
    s["new_per_day"] = max(0, min(200, int(s.get("new_per_day") or 0)))
    return s


def save_settings(uid, exam_date, new_per_day, sources, domains):
    stamp = datetime.now().isoformat(timespec="seconds")
    if _rows("SELECT user_id FROM srs_settings WHERE user_id=?", (uid,)):
        _run("UPDATE srs_settings SET exam_date=?, new_per_day=?, sources=?, domains=?, updated_at=? WHERE user_id=?",
             (exam_date, new_per_day, sources, domains, stamp, uid))
    else:
        _run("INSERT INTO srs_settings (user_id, exam_date, new_per_day, sources, domains, updated_at) VALUES (?,?,?,?,?,?)",
             (uid, exam_date, new_per_day, sources, domains, stamp))


def exam_ts(settings):
    d = (settings.get("exam_date") or "").strip()
    if not d:
        return None
    try:
        dt = datetime.strptime(d, "%Y-%m-%d").replace(hour=8, tzinfo=_tz())
        return dt.timestamp()
    except ValueError:
        return None


# ------------------------------------------------------------------------------------- scheduler
def _fuzz(days):
    if days < 2.5:
        return days
    return days * random.uniform(0.95, 1.05)


def _cap(days, now, exam):
    days = min(days, MAX_INTERVAL)
    if exam and exam > now:
        left = (exam - now) / DAY
        days = min(days, max(1.0, left * 0.45))
    return max(days, 0.0)


def schedule(card, rating, now=None, exam=None):
    """Return the updated card dict for a rating 1-4. Pure function (no I/O)."""
    now = now or time.time()
    c = dict(card)
    state = c.get("state") or "new"
    ease = float(c.get("ease") or 2.5)
    ivl = float(c.get("interval_days") or 0)
    c["reps"] = int(c.get("reps") or 0) + 1
    c["last_review"] = now
    if state in ("new", "learning"):
        if rating == 1:
            c.update(state="learning", due_at=now + 1 * MIN, interval_days=0)
        elif rating == 2:
            c.update(state="learning", due_at=now + 6 * MIN, interval_days=0)
        elif rating == 3:
            d = _cap(1.0, now, exam)
            c.update(state="review", interval_days=d, due_at=now + d * DAY)
        else:
            d = _cap(4.0, now, exam)
            c.update(state="review", interval_days=d, due_at=now + d * DAY, ease=min(3.5, ease + 0.15))
    elif state == "relearning":
        if rating in (1, 2):
            c.update(due_at=now + (1 if rating == 1 else 6) * MIN)
        else:
            d = _cap(max(1.0, float(c.get("relearn_interval") or 1.0)) * (1.3 if rating == 4 else 1.0), now, exam)
            c.update(state="review", interval_days=d, due_at=now + d * DAY)
    else:  # review
        # credit for reviewing late: use the actual elapsed time when it is longer than planned
        last = float(c.get("last_review_prev") or 0) or (now - ivl * DAY)
        elapsed = max(ivl, (now - last) / DAY) if last else ivl
        if rating == 1:
            ease = max(1.3, ease - 0.20)
            c.update(state="relearning", lapses=int(c.get("lapses") or 0) + 1, ease=ease,
                     relearn_interval=max(1.0, ivl * 0.25), due_at=now + 10 * MIN, interval_days=0)
        else:
            if rating == 2:
                ease = max(1.3, ease - 0.15)
                d = max(ivl + 1, ivl * 1.2)
            elif rating == 3:
                d = max(ivl + 1, (ivl + (elapsed - ivl) / 2) * ease)
            else:
                ease = min(3.5, ease + 0.15)
                d = max(ivl + 2, (ivl + (elapsed - ivl)) * ease * 1.3)
            d = _cap(_fuzz(d), now, exam)
            c.update(state="review", ease=ease, interval_days=d, due_at=now + d * DAY)
    return c


def preview_intervals(card, now=None, exam=None):
    """Human labels for what each button would do (shown under the buttons)."""
    out = {}
    random_state = random.getstate()
    for r in (1, 2, 3, 4):
        n = schedule(card, r, now, exam)
        secs = n["due_at"] - (now or time.time())
        out[r] = _fmt(secs)
    random.setstate(random_state)
    return out


def _fmt(secs):
    if secs < 3600:
        return f"{max(1, round(secs / 60))} min"
    if secs < 0.9 * DAY:
        return f"{round(secs / 3600)} h"
    d = secs / DAY
    if d < 30:
        return f"{round(d)} d"
    if d < 365:
        return f"{d / 30:.1f} mo"
    return f"{d / 365:.1f} y"


# ------------------------------------------------------------------------------------- card content
_TAG = re.compile(r"<[^>]+>")


def _clean(t):
    return html.unescape(_TAG.sub("", str(t or ""))).strip()


def _first_sentences(t, n=3, limit=520):
    t = _clean(t)
    parts = re.split(r"(?<=[.!?])\s+", t)
    out = " ".join(parts[:n])
    return out if len(out) <= limit else out[:limit].rsplit(" ", 1)[0] + "…"


class Catalog:
    """All cards available on the site, built once from the in-memory banks."""

    def __init__(self, data, paused=lambda: set(), facts=None, facts_by_qid=None):
        self.data = data
        self.facts = facts or {}            # {card_key: {qid, front, back, hook}}
        self.facts_by_qid = facts_by_qid or {}  # {qid: [card_key, ...]} incl. merged aliases
        self.paused = paused
        self.cards = {}
        self.order = []
        bank = getattr(data, "CLINICAL_CHALLENGES_V119", []) or []
        for q in bank:
            qid = q.get("id")
            if not qid or not q.get("choices") or q.get("answer") is None:
                continue
            board = q.get("tier") == "Curated board-style"
            if qid.startswith("img_") or q.get("image_url") or q.get("figure_html") or q.get("figure_static"):
                kind = "image"
            elif board:
                kind = "board"
            else:
                continue  # templated coverage items are not carded
            self._add("q:" + qid, kind, q)
            if board:
                for key in self.facts_by_qid.get(qid, []):
                    if self.facts.get(key, {}).get("qid") == qid:
                        self._add("f:" + key, "fact", q)
        for q in getattr(data, "CONCEPT_CHECKS_V112", []) or []:
            if not q.get("id"):
                continue
            mcq = bool(q.get("choices")) and q.get("answer") is not None
            # v72: open-ended concept checks ("...what is the initial management strategy, and what
            # would change the next step?") have paragraph answers built from the curriculum text;
            # they work as think-aloud prompts on the concept-check page but not as flashcards.
            if mcq:
                self._add("cc:" + q["id"], "check", q)

    def _add(self, cid, kind, q):
        self.cards[cid] = {"id": cid, "kind": kind, "domain": q.get("domain") or "", "topic": q.get("topic") or "",
                           "concept_id": q.get("concept_id") or ""}
        self.order.append(cid)

    def source(self, cid):
        if cid.startswith("f:"):
            fc = self.facts.get(cid[2:]) or {}
            return (getattr(self.data, "CLINICAL_CHALLENGE_BY_ID_V119", {}) or {}).get(fc.get("qid") or cid[2:])
        if cid.startswith("q:"):
            return (getattr(self.data, "CLINICAL_CHALLENGE_BY_ID_V119", {}) or {}).get(cid[2:])
        if cid.startswith("cc:"):
            idx = getattr(self.data, "CONCEPT_CHECK_BY_ID_V112", None)
            if idx is None:
                idx = {q.get("id"): q for q in getattr(self.data, "CONCEPT_CHECKS_V112", [])}
                self.data.CONCEPT_CHECK_BY_ID_V112 = idx
            return idx.get(cid[3:])
        return None

    def render(self, cid):
        out = self._render(cid)
        if out:
            meta = self.cards.get(cid) or {}
            concept = meta.get("concept_id") or ""
            if concept:
                from urllib.parse import quote
                # v99: every card links back to the curriculum topic it tests
                out["learn_link"] = "/concept/id/" + quote(concept, safe="")
                out["learn_label"] = "Learn the topic: " + (out.get("topic") or "curriculum")
        return out

    def _render(self, cid):
        meta = self.cards.get(cid)
        q = self.source(cid)
        if not meta or not q:
            return None
        if cid.startswith("f:"):
            fc = self.facts.get(cid[2:]) or {}
            return {
                "id": cid, "kind": "fact", "domain": meta["domain"], "topic": _clean(meta["topic"]),
                "stem": _clean(fc.get("front")), "image_url": None, "image_credit": "", "figure_html": "",
                "figure_static": "", "answer": _clean(fc.get("back")), "hook": _clean(fc.get("hook")),
                "pearl": _clean(q.get("board_pearl")),
                "why": "", "link": "/clinical-challenge/" + (fc.get("qid") or cid[2:]),
                "link_label": "See it as a board question",
            }
        choices = list(q.get("choices") or [])
        try:
            ans_i = int(q.get("answer"))
        except (TypeError, ValueError):
            ans_i = -1
        answer = _clean(choices[ans_i]) if 0 <= ans_i < len(choices) else _clean(q.get("answer_text"))
        link = ("/clinical-challenge/" + cid[2:]) if cid.startswith("q:") else ("/concept-check/" + cid[3:])
        return {
            "id": cid, "kind": meta["kind"], "domain": meta["domain"], "topic": _clean(q.get("answer_topic") or meta["topic"]),
            "stem": _clean(q.get("stem") or q.get("question") or q.get("prompt")),
            "image_url": q.get("image_url"), "image_credit": _clean(q.get("image_credit")),
            "figure_html": q.get("figure_html") or "",
            "figure_static": q.get("figure_static") or "",
            "answer": answer,
            "pearl": _clean(q.get("board_pearl")),
            "why": "" if (q.get("answer_text") and not choices) else _first_sentences(q.get("explanation"), 3),
            "link": link,
        }


# ------------------------------------------------------------------------------------- per-user ops
def _card_row(uid, cid):
    r = _rows("SELECT * FROM srs_cards WHERE user_id=? AND card_id=?", (uid, cid))
    return r[0] if r else None


def _save(uid, c, is_new_row):
    vals = (c.get("state"), float(c.get("ease") or 2.5), float(c.get("interval_days") or 0), float(c.get("due_at") or 0),
            int(c.get("reps") or 0), int(c.get("lapses") or 0), c.get("last_review"), float(c.get("relearn_interval") or 0))
    if is_new_row:
        _run("INSERT INTO srs_cards (state, ease, interval_days, due_at, reps, lapses, last_review, relearn_interval, "
             "introduced_at, user_id, card_id) VALUES (?,?,?,?,?,?,?,?,?,?,?)", vals + (time.time(), uid, c["card_id"]))
    else:
        _run("UPDATE srs_cards SET state=?, ease=?, interval_days=?, due_at=?, reps=?, lapses=?, last_review=?, "
             "relearn_interval=? WHERE user_id=? AND card_id=?", vals + (uid, c["card_id"]))


def rate(uid, cid, rating, source="cards", now=None):
    now = now or time.time()
    settings = get_settings(uid)
    row = _card_row(uid, cid)
    was_new = row is None or (row.get("state") == "new")
    base = row or {"card_id": cid, "state": "new", "ease": 2.5, "interval_days": 0}
    if row:
        base["last_review_prev"] = row.get("last_review")
    nxt = schedule(base, int(rating), now, exam_ts(settings))
    nxt["card_id"] = cid
    _save(uid, nxt, row is None)
    _run("INSERT INTO srs_log (user_id, card_id, rating, source, was_new, interval_days, ts) VALUES (?,?,?,?,?,?,?)",
         (uid, cid, int(rating), source, 1 if was_new else 0, float(nxt.get("interval_days") or 0), now))
    return nxt


# ------------------------------------------------------------------------------------- undo (v100)
UNDO_KEEP = 50          # undo steps kept per user
UNDO_WINDOW = 12 * 3600  # a rating can be undone for 12 hours


def rate_with_undo(uid, cid, rating, now=None):
    """Rate a card from a Flashcards session and remember how it was, so the rating can be undone."""
    now = now or time.time()
    row = _card_row(uid, cid)
    _run("INSERT INTO srs_undo (user_id, card_id, prev, ts) VALUES (?,?,?,?)",
         (uid, cid, json.dumps(row) if row else None, now))
    old = _rows("SELECT id FROM srs_undo WHERE user_id=? ORDER BY id DESC", (uid,))[UNDO_KEEP:]
    if old:
        _run("DELETE FROM srs_undo WHERE user_id=? AND id<=?", (uid, old[0]["id"]))
    return rate(uid, cid, rating, source="cards", now=now)


def can_undo(uid, now=None):
    now = now or time.time()
    r = _rows("SELECT COUNT(*) AS n FROM srs_undo WHERE user_id=? AND ts>=?", (uid, now - UNDO_WINDOW))
    return bool(r and int(r[0]["n"] or 0))


def undo_last(uid, now=None):
    """Put the most recently rated card back exactly as it was. Returns (card_id, restored_row) or (None, None)."""
    now = now or time.time()
    r = _rows("SELECT id, card_id, prev FROM srs_undo WHERE user_id=? AND ts>=? ORDER BY id DESC LIMIT 1",
              (uid, now - UNDO_WINDOW))
    if not r:
        return None, None
    u = r[0]
    cid = u["card_id"]
    prev = json.loads(u["prev"]) if u.get("prev") else None
    if prev is None:
        _run("DELETE FROM srs_cards WHERE user_id=? AND card_id=?", (uid, cid))
    else:
        _run("UPDATE srs_cards SET state=?, ease=?, interval_days=?, due_at=?, reps=?, lapses=?, last_review=?, "
             "relearn_interval=?, introduced_at=? WHERE user_id=? AND card_id=?",
             (prev.get("state"), prev.get("ease"), prev.get("interval_days"), prev.get("due_at"), prev.get("reps"),
              prev.get("lapses"), prev.get("last_review"), prev.get("relearn_interval"), prev.get("introduced_at"),
              uid, cid))
    # drop the review from the log too, so today's new-card count and stats are as before
    _run("DELETE FROM srs_log WHERE id = (SELECT MAX(id) FROM srs_log WHERE user_id=? AND card_id=? AND source='cards')",
         (uid, cid))
    _run("DELETE FROM srs_undo WHERE id=?", (u["id"],))
    return cid, prev


def record_answer(uid, qid, correct, catalog=None):
    """Hook for answers given anywhere on the site (bank, exams, tutor blocks).

    v58: the question's fact card is the one scheduled (a miss puts that fact in the deck);
    the full-vignette card is also scheduled when the user has vignette cards switched on."""
    if not uid or not qid:
        return
    targets = []
    if catalog is not None and catalog.facts_by_qid.get(qid):
        targets += ["f:" + k for k in catalog.facts_by_qid[qid] if ("f:" + k) in catalog.cards]
    elif catalog is None or ("f:" + qid) in catalog.cards:
        targets.append("f:" + qid)
    if catalog is not None and ("q:" + qid) in catalog.cards:
        srcs, _ = _filters(get_settings(uid))
        if catalog.cards["q:" + qid]["kind"] in srcs or not targets:
            targets.append("q:" + qid)
    for cid in targets:
        row = _card_row(uid, cid)
        if correct and row and row.get("state") in ("review",) and float(row.get("due_at") or 0) > time.time():
            continue  # answered early and correctly: do not inflate the interval
        if correct and not row and cid.startswith("f:"):
            continue  # a correct answer does not pull a brand-new fact card into the deck
        rate(uid, cid, 3 if correct else 1, source="answer")


def _filters(settings):
    srcs = {s for s in (settings.get("sources") or "").split(",") if s}
    doms = {d for d in (settings.get("domains") or "").split("|") if d}
    return srcs, doms


def eligible_new(uid, catalog, settings, domain_weakness=None):
    srcs, doms = _filters(settings)
    seen = {r["card_id"] for r in _rows("SELECT card_id FROM srs_cards WHERE user_id=?", (uid,))}
    paused = catalog.paused() or set()
    pool = [c for c in catalog.order if c not in seen and catalog.cards[c]["kind"] in srcs
            and (not doms or catalog.cards[c]["domain"] in doms) and c[2:].split("~")[0] not in paused]
    # weakest domains first, then interleave across domains so one sitting is mixed
    weak = domain_weakness or {}
    by_dom = {}
    for c in pool:
        by_dom.setdefault(catalog.cards[c]["domain"], []).append(c)
    rnd = random.Random(f"{uid}-new")
    for v in by_dom.values():
        rnd.shuffle(v)
    doms_sorted = sorted(by_dom, key=lambda d: (weak.get(d, 50), d))
    out = []
    while any(by_dom.values()):
        for d in doms_sorted:
            if by_dom[d]:
                out.append(by_dom[d].pop())
    return out


def new_today(uid, now=None):
    r = _rows("SELECT COUNT(*) AS n FROM srs_log WHERE user_id=? AND was_new=1 AND source IN ('cards','offline') AND ts>=?",
              (uid, day_start(now)))
    return int(r[0]["n"]) if r else 0


def due_cards(uid, now=None, learn_ahead=20 * MIN):
    now = now or time.time()
    rows = _rows("SELECT card_id, state, due_at FROM srs_cards WHERE user_id=? AND state<>'new' AND due_at<=? ORDER BY due_at",
                 (uid, now + learn_ahead))
    return rows


def summary(uid, catalog, now=None):
    now = now or time.time()
    s = get_settings(uid)
    rows = [r for r in _rows("SELECT card_id, state, due_at, interval_days FROM srs_cards WHERE user_id=?", (uid,))
            if r["card_id"] in catalog.cards]
    due_now = sum(1 for r in rows if r["state"] != "new" and (r["due_at"] or 0) <= now)
    learning = sum(1 for r in rows if r["state"] in ("learning", "relearning"))
    mature = sum(1 for r in rows if r["state"] == "review" and (r["interval_days"] or 0) >= 21)
    young = sum(1 for r in rows if r["state"] == "review" and (r["interval_days"] or 0) < 21)
    srcs, doms = _filters(s)
    total = sum(1 for c in catalog.order if catalog.cards[c]["kind"] in srcs and (not doms or catalog.cards[c]["domain"] in doms))
    seen = len(rows)
    new_left_today = max(0, s["new_per_day"] - new_today(uid, now))
    # 14-day forecast of reviews by local day
    ds = day_start(now)
    fc = [0] * 14
    for r in rows:
        if r["state"] == "new":
            continue
        d = int(max(0, (float(r["due_at"] or 0) - ds) // DAY))
        if d < 14:
            fc[d] += 1
    ex = exam_ts(s)
    days_left = max(0, int((ex - now) // DAY)) if ex else None
    unseen = max(0, total - seen)
    needed = (unseen + days_left - 1) // days_left if days_left else None
    streak = study_streak(uid, now)
    retention = recent_retention(uid, now)
    return {"due_now": due_now, "learning": learning, "young": young, "mature": mature, "seen": seen, "total": total,
            "unseen": unseen, "new_left_today": new_left_today, "forecast": fc, "days_left": days_left,
            "new_needed_per_day": needed, "settings": s, "streak": streak, "retention": retention}


def study_streak(uid, now=None):
    now = now or time.time()
    rows = _rows("SELECT ts FROM srs_log WHERE user_id=? AND ts>=? ", (uid, now - 400 * DAY))
    days = {day_start(r["ts"]) for r in rows}
    streak, d = 0, day_start(now)
    if d not in days:
        d -= DAY  # today not done yet: count from yesterday
    while d in days:
        streak += 1
        d -= DAY
    return streak


def recent_retention(uid, now=None):
    now = now or time.time()
    r = _rows("SELECT rating FROM srs_log WHERE user_id=? AND was_new=0 AND ts>=?", (uid, now - 30 * DAY))
    if len(r) < 10:
        return None
    return round(100 * sum(1 for x in r if int(x["rating"]) > 1) / len(r))


def _today_new_by_domain(uid, catalog, now=None):
    rows = _rows("SELECT card_id FROM srs_log WHERE user_id=? AND was_new=1 AND source='cards' AND ts>=?", (uid, day_start(now)))
    out = {}
    for r in rows:
        d = (catalog.cards.get(r["card_id"]) or {}).get("domain", "")
        out[d] = out.get(d, 0) + 1
    return out


def next_card(uid, catalog, domain_weakness=None, now=None):
    """Order: cards actually due, then today's new cards (rotating across domains, weakest first),
    then learning cards a few minutes early so a session can finish."""
    now = now or time.time()
    due = [r for r in due_cards(uid, now) if r["card_id"] in catalog.cards]  # skip retired cards
    real = [r for r in due if (r["due_at"] or 0) <= now]
    if real:
        return real[0]["card_id"], "review"
    s = get_settings(uid)
    if new_today(uid, now) < s["new_per_day"]:
        pool = eligible_new(uid, catalog, s, domain_weakness)
        if pool:
            weak = domain_weakness or {}
            done = _today_new_by_domain(uid, catalog, now)
            first = {}
            for c in pool:
                first.setdefault(catalog.cards[c]["domain"], c)
            d = min(first, key=lambda k: (done.get(k, 0), weak.get(k, 50), k))
            return first[d], "new"
    if due:
        return due[0]["card_id"], "review"
    return None, None


# ------------------------------------------------------------------------------------- web
def install_srs_v560(app, data, app_mod=None):
    from flask import jsonify, redirect, render_template, request, url_for

    ensure_schema()
    q540 = getattr(data, "QUALITY_V540", {}) or {}
    try:
        import facts_v580
        facts, facts_by_qid = facts_v580.load()
    except Exception:
        facts, facts_by_qid = {}, {}
    catalog = Catalog(data, paused=q540.get("paused_ids", lambda: set()), facts=facts, facts_by_qid=facts_by_qid)
    data.SRS_V560 = {"catalog": catalog}
    try:
        migrate_v580(catalog)
    except Exception:
        pass

    def uid():
        return db._current_user_id()

    def weakness(u):
        try:
            return db.unified_domain_mastery(user_id=u)
        except Exception:
            return {}

    # --- every answer on the site feeds the card schedule
    import quality_v540 as qv
    orig = qv.record_review_answer

    def record_review_answer_v560(u, qid, correct):
        orig(u, qid, correct)
        try:
            if ("q:" + str(qid)) in catalog.cards or catalog.facts_by_qid.get(str(qid)):
                record_answer(u, str(qid), bool(correct), catalog)
        except Exception:
            pass

    qv.record_review_answer = record_review_answer_v560
    if isinstance(q540, dict):
        q540["record_review_answer"] = record_review_answer_v560

    def cards_home():
        u = uid()
        sm = summary(u, catalog)
        doms = sorted({c["domain"] for c in catalog.cards.values() if c["domain"]})
        return render_template("cards_v560.html", sm=sm, domains=doms,
                               kinds={k: sum(1 for c in catalog.cards.values() if c["kind"] == k) for k in KINDS}, settings=get_settings(u))

    def cards_settings():
        u = uid()
        f = request.form
        exam = (f.get("exam_date") or "").strip()
        try:
            if exam:
                datetime.strptime(exam, "%Y-%m-%d")
        except ValueError:
            exam = ""
        try:
            npd = max(0, min(200, int(f.get("new_per_day") or 20)))
        except ValueError:
            npd = 20
        srcs = ",".join(k for k in KINDS if f.get("src_" + k)) or "fact"
        doms = "|".join(f.getlist("domains"))
        save_settings(u, exam, npd, srcs, doms)
        return redirect(url_for("cards_home_v560"))

    def cards_study():
        return render_template("cards_study_v560.html")

    def _payload(u, now=None):
        cid, kind = next_card(u, catalog, weakness(u), now)
        sm = summary(u, catalog, now)
        counts = {"due": sm["due_now"], "learning": sm["learning"], "new_left": sm["new_left_today"]}
        if not cid:
            return {"done": True, "counts": counts, "can_undo": can_undo(u)}
        card = catalog.render(cid)
        if not card:
            # source vanished: drop the card from the schedule and move on
            _run("DELETE FROM srs_cards WHERE user_id=? AND card_id=?", (u, cid))
            return _payload(u, now)
        row = _card_row(u, cid) or {"state": "new", "ease": 2.5, "interval_days": 0}
        card["queue"] = kind
        card["state"] = row.get("state")
        card["intervals"] = preview_intervals(row, exam=exam_ts(get_settings(u)))
        return {"done": False, "card": card, "counts": counts, "can_undo": can_undo(u)}

    def cards_missed():
        """v99: cards rated Again in the last 30 days, grouped by curriculum topic."""
        u = uid()
        since = time.time() - 30 * DAY
        rows = _rows("SELECT card_id, MAX(ts) AS last, COUNT(*) AS n FROM srs_log WHERE user_id=? AND rating=1 AND ts>=? "
                     "GROUP BY card_id ORDER BY last DESC", (u, since))
        topics = {}
        for r in rows:
            c = catalog.render(r["card_id"])
            if not c:
                continue
            key = c.get("learn_link") or c.get("topic") or ""
            t = topics.setdefault(key, {"topic": c.get("topic") or "", "domain": c.get("domain") or "",
                                        "learn_link": c.get("learn_link"), "cards": [], "misses": 0, "last": 0})
            t["cards"].append({"stem": c.get("stem"), "answer": c.get("answer"), "link": c.get("link"),
                               "n": int(r["n"] or 0)})
            t["misses"] += int(r["n"] or 0)
            t["last"] = max(t["last"], float(r["last"] or 0))
        groups = sorted(topics.values(), key=lambda t: (-t["misses"], -t["last"]))
        return render_template("cards_missed_v990.html", groups=groups)

    def _ver(payload):
        # v101: lets an open study tab notice that the site was updated and offer a reload
        payload["v"] = app.jinja_env.globals.get("ASSET_V")
        return payload

    def api_next():
        return jsonify(_ver(_payload(uid())))

    def api_rate():
        body = request.get_json(force=True) or {}
        cid = str(body.get("card_id") or "")
        try:
            r = int(body.get("rating"))
        except (TypeError, ValueError):
            r = 0
        if cid not in catalog.cards or r not in RATINGS:
            return jsonify({"error": "bad card or rating"}), 400
        u = uid()
        rate_with_undo(u, cid, r)
        return jsonify(_ver(_payload(u)))

    def api_undo():
        """v100: undo the last rating and show that card again, front side up."""
        u = uid()
        cid, prev = undo_last(u)
        if not cid:
            return jsonify(dict(_payload(u), undone=False))
        card = catalog.render(cid)
        if not card:
            return jsonify(dict(_payload(u), undone=False))
        row = prev or {"state": "new", "ease": 2.5, "interval_days": 0}
        sm = summary(u, catalog)
        card["queue"] = "new" if row.get("state") in (None, "new") else "review"
        card["state"] = row.get("state")
        card["intervals"] = preview_intervals(row, exam=exam_ts(get_settings(u)))
        return jsonify({"done": False, "card": card, "undone": True, "can_undo": can_undo(u),
                        "counts": {"due": sm["due_now"], "learning": sm["learning"], "new_left": sm["new_left_today"]}})

    # --- v60: offline study. The page saves a pack of upcoming cards and queues ratings
    # made without a connection; /api/cards/sync replays them at their real review times.
    def api_pack():
        u = uid()
        now = time.time()
        s = get_settings(u)
        due_rows = _rows("SELECT card_id, state, due_at FROM srs_cards WHERE user_id=? AND state<>'new' AND due_at<=? "
                         "ORDER BY due_at", (u, now + 3 * DAY))[:400]
        new_ids = eligible_new(u, catalog, s, weakness(u))[: min(90, max(0, s["new_per_day"]) * 3)]
        out = []
        for r in due_rows:
            c = catalog.render(r["card_id"])
            if c:
                c.update({"state": r["state"], "due_at": float(r["due_at"] or 0), "queue": "due"})
                out.append(c)
        for cid in new_ids:
            c = catalog.render(cid)
            if c:
                c.update({"state": "new", "due_at": 0, "queue": "new"})
                out.append(c)
        return jsonify({"made_at": now, "new_left_today": max(0, s["new_per_day"] - new_today(u, now)),
                        "new_per_day": s["new_per_day"], "cards": out})

    def api_sync():
        u = uid()
        body = request.get_json(force=True, silent=True) or {}
        items = body.get("ratings") or []
        now = time.time()
        applied, skipped = 0, 0
        for it in sorted((i for i in items if isinstance(i, dict)), key=lambda i: float(i.get("ts") or 0))[:2000]:
            cid = str(it.get("card_id") or "")
            try:
                r = int(it.get("rating"))
                ts = float(it.get("ts"))
            except (TypeError, ValueError):
                skipped += 1
                continue
            if cid not in catalog.cards or r not in RATINGS or not (now - 14 * DAY <= ts <= now + 60):
                skipped += 1
                continue
            row = _card_row(u, cid)
            if row and float(row.get("last_review") or 0) >= ts:
                skipped += 1  # already reviewed later on another device
                continue
            rate(u, cid, r, source="offline", now=min(ts, now))
            applied += 1
        return jsonify({"applied": applied, "skipped": skipped})

    app.jinja_env.globals["cards_due_v560"] = lambda: (lambda sm: {"due": sm["due_now"], "new": sm["new_left_today"],
                                                                     "days_left": sm["days_left"]})(summary(uid(), catalog))
    routes = [
        ("/cards", "cards_home_v560", cards_home, ["GET"]),
        ("/cards/settings", "cards_settings_v560", cards_settings, ["POST"]),
        ("/cards/study", "cards_study_v560", cards_study, ["GET"]),
        ("/cards/missed", "cards_missed_v990", cards_missed, ["GET"]),
        ("/api/cards/next", "api_cards_next_v560", api_next, ["GET"]),
        ("/api/cards/rate", "api_cards_rate_v560", api_rate, ["POST"]),
        ("/api/cards/undo", "api_cards_undo_v100", api_undo, ["POST"]),
        ("/api/cards/pack", "api_cards_pack_v600", api_pack, ["GET"]),
        ("/api/cards/sync", "api_cards_sync_v600", api_sync, ["POST"]),
    ]
    served = getattr(app, "_got_first_request", False)
    if served:
        app._got_first_request = False
    try:
        for rule, name, fn, methods in routes:
            if name not in app.view_functions:
                app.add_url_rule(rule, name, fn, methods=methods)
    finally:
        if served:
            app._got_first_request = True
    counts = {k: sum(1 for c in catalog.cards.values() if c["kind"] == k) for k in KINDS}
    data.SRS_V560["counts"] = counts
    return {"cards": len(catalog.cards), **counts}
