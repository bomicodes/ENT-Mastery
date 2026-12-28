"""Every v104 picture resolves to real topics/maps, has files on disk, and renders."""
import os
from urllib.parse import quote
import daily_path_entry_v403 as entry
from concept_pictures_v1040 import load_pictures

am = entry.production.runtime_entry.app_mod
data = entry.production.runtime_entry.data
topics = {m["topic"]: d for d, ms in am.DEEP_MODULES_V6.items() for m in ms}
maps = {x["topic"] for x in data.ANATOMY_ATLAS_V97}
pics = load_pictures()
assert len({p["slug"] for p in pics}) == len(pics), "duplicate slug"
for p in pics:
    assert p["topics"] or p.get("staging"), p["slug"]
    for t in p["topics"]:
        assert t in topics, (p["slug"], t)
    for t in p["maps"]:
        assert t in maps, (p["slug"], t)
    for suffix in ("", "_t"):
        path = f"static/pictures/{p['slug']}{suffix}.webp"
        assert os.path.getsize(path) > 2000, path
    assert p["alt"].strip()

client = entry.app.test_client()
with client.session_transaction() as s:
    for k in ("user", "user_id", "username"):
        s.setdefault(k, "audit")
bodies = {}
for p in pics:
    for t in p["topics"]:
        if t not in bodies:
            r = client.get(f"/concept?domain={quote(topics[t])}&topic={quote(t)}")
            bodies[t] = r.get_data(as_text=True) if r.status_code == 200 else f"HTTP {r.status_code}"
        assert f"pictures/{p['slug']}.webp" in bodies[t], (p["slug"], t, bodies[t][:80])
for p in pics:
    for t in p.get("staging", []):
        assert f"pictures/{p['slug']}.webp" in client.get(f"/staging/{t.split('|')[0]}").get_data(as_text=True), (p["slug"], t)
r = client.get("/anatomy")
html = r.get_data(as_text=True)
assert r.status_code == 200
for p in pics:
    assert f"pictures/{p['slug']}_t.webp" in html, p["slug"]
slots = sum(len(p.get("staging", [])) for p in pics)
or_page = client.get("/case-tomorrow").get_data(as_text=True)
assert "static/pictures/" not in or_page, "pictures must not appear on OR cards"
print(f"PASS: {len(pics)} pictures on {len(bodies)} topic pages and in the atlas; {slots} staging-page placements")
