"""v103: Rapid recall set. One-line, five-choice questions on basic science, pharmacology,
embryology, sleep staging and allergy math, to complement the long clinical vignettes.

Content lives in ``recall_v1030/*.py`` as ITEMS tuples:
(topic, focus, stem, correct, [(distractor, why it is wrong) x4], explanation, pearl).
Questions join the practice bank under their own tier, so the default board-style pool,
the blueprint exams and the flashcard deck do not change.
"""
import hashlib
import importlib
import pkgutil

from clinical_challenge_vignettes_v490 import MODE

TIER = "Rapid recall"


def _slug(text):
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:10]


def load():
    import recall_v1030
    out = []
    for info in sorted(pkgutil.iter_modules(recall_v1030.__path__), key=lambda i: i.name):
        out += importlib.import_module("recall_v1030." + info.name).ITEMS
    return out


def install_rapid_recall_v1030(data, app_mod):
    topics = {}
    for domain, mods in data.DEEP_MODULES_V6.items():
        for m in mods:
            topics.setdefault(m["topic"], (domain, app_mod._v6_item_id(domain, m["topic"])))
    bank = data.CLINICAL_CHALLENGES_V119
    existing = {q.get("id") for q in bank}
    added, rejected = [], []
    for n, (topic, focus, stem, correct, wrong, explanation, pearl) in enumerate(load()):
        # The id follows the stem, so inserting or reordering items never moves saved answers.
        qid = "recall-" + _slug(stem)
        if topic not in topics or len(wrong) != 4 or focus not in MODE or qid in existing:
            rejected.append((qid, stem))
            continue
        domain, cid = topics[topic]
        # Shuffle distractors by hash; the key rotates through A-E in a fixed scrambled order.
        opts = sorted(wrong, key=lambda w: _slug(stem + w[0]))
        answer = (3, 0, 4, 1, 2, 4, 2, 0, 3, 1, 0, 2, 1, 4, 3)[n % 15]
        choices = [w[0] for w in opts]
        why = [w[1] for w in opts]
        choices.insert(answer, correct)
        why.insert(answer, "Correct.")
        row = {"id": qid, "domain": domain, "topic": topic, "concept_id": cid, "stem": stem,
               "choices": choices, "answer": answer, "explanation": explanation, "why_wrong": why,
               "board_pearl": pearl, "learning_stage": "foundation", "focus": focus,
               "mode": MODE[focus], "tier": TIER, "authored_v1030": True}
        bank.append(row)
        existing.add(qid)
        added.append(row)
    for holder in (data, app_mod):
        by_id = getattr(holder, "CLINICAL_CHALLENGE_BY_ID_V119", None)
        if isinstance(by_id, dict):
            by_id.update({q["id"]: q for q in added})
    result = {"added": len(added), "rejected": rejected, "bank_total": len(bank)}
    data.RAPID_RECALL_V1030 = result
    return result
