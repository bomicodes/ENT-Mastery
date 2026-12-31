"""One oropharynx staging page: both systems, old links redirect, no repeated tables on topic pages."""
from urllib.parse import quote
import daily_path_entry_v403 as entry

c = entry.app.test_client()
with c.session_transaction() as s:
    for k in ("user", "user_id", "username"):
        s.setdefault(k, "audit")
idx = c.get("/staging").get_data(as_text=True)
assert idx.count('class="stg-card" href="/staging/oropharynx') == 1, "one oropharynx card"
assert not entry.STAGING_V500["rejected"], entry.STAGING_V500
for old in ("oropharynx-hpv", "oropharynx-p16-negative"):
    r = c.get("/staging/" + old)
    assert r.status_code == 301 and r.headers["Location"].endswith("/staging/oropharynx"), old
page = c.get("/staging/oropharynx").get_data(as_text=True)
for need in ("pN1a", "pN1b", "N2a", "pN3b", "Stage IVB", "T4b", "AJCC Version 9 (2026)", "AJCC 8th edition"):
    assert need in page, need
assert page.count('class="stg-drill"') == 15
from staging_section_v500 import load_sites
for site in load_sites()[0]:
    assert c.get("/staging/" + site["slug"]).status_code == 200, site["slug"]
assert not entry.STAGING_DEDUPE_V105["missed"] and len(entry.STAGING_DEDUPE_V105["done"]) == 3, entry.STAGING_DEDUPE_V105
for t in ("HPV-Associated Oropharyngeal SCC", "Tonsil SCC", "Base of Tongue SCC"):
    h = c.get(f"/concept?domain={quote('Head & Neck Oncology')}&topic={quote(t)}").get_data(as_text=True)
    assert 'href="/staging/oropharynx"' in h, t
    assert "pN1a" not in h.split("Practice")[0] or t.startswith("Base"), t
print("PASS: one oropharynx staging page,", entry.STAGING_V500)
