"""v103 audit: the Rapid recall set loads whole, is well formed, and works with five choices."""
import os
from collections import Counter

os.environ.setdefault("ENT_MASTERY_AUDIT_MODE", "1")
import daily_path_entry_v403 as entry
import rapid_recall_v1030 as rr

data = entry.production.runtime_entry.data
qs = [q for q in data.CLINICAL_CHALLENGES_V119 if q.get("tier") == rr.TIER]
assert not data.RAPID_RECALL_V1030["rejected"], data.RAPID_RECALL_V1030["rejected"]
assert len(qs) == len(rr.load()), (len(qs), len(rr.load()))
keyed = {item[2]: item[3] for item in rr.load()}
for q in qs:
    assert len(q["choices"]) == len(set(q["choices"])) == len(q["why_wrong"]) == 5, q["id"]
    assert q["choices"][q["answer"]] == keyed[q["stem"]], q["id"]
    assert q["why_wrong"][q["answer"]] == "Correct." and q["why_wrong"].count("Correct.") == 1, q["id"]
    assert len(q["stem"].split()) <= 25, (q["id"], "stem too long for rapid recall")
    assert data.CLINICAL_CHALLENGE_BY_ID_V119[q["id"]] is q, q["id"]
counts = Counter(q["answer"] for q in qs)
assert max(counts.values()) - min(counts.values()) <= 3, counts
longest = sum(len(q["choices"][q["answer"]]) > max(len(c) for i, c in enumerate(q["choices"]) if i != q["answer"]) for q in qs)
assert longest <= 0.3 * len(qs), longest
client = entry.app.test_client()
for q in qs:
    page = client.get("/clinical-challenge/" + q["id"])
    assert page.status_code == 200 and b'data-choice="4"' in page.data, q["id"]
print("Rapid recall v103 audit passed:", len(qs), "questions; key spread", dict(sorted(counts.items())), "; longest key", longest)
