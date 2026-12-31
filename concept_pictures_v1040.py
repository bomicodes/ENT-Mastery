"""v104: labeled teaching pictures at the top of topic pages and in the Anatomy Atlas.

Data lives in concept_pictures_v1040.json; image files are static/pictures/<slug>.webp
with a small <slug>_t.webp thumbnail. To add a picture, add both files and one entry.
Pictures are deliberately NOT shown on OR cards.

Anatomy adapted from BodyParts3D is CC BY-SA 2.1 JP: keep the credit line under
every picture whose entry has "bp3d": true.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "concept_pictures_v1040.json")


def load_pictures():
    with open(PATH, encoding="utf-8") as fh:
        return json.load(fh)


def install_concept_pictures_v1040(data, app_mod, app):
    pictures = load_pictures()
    topics = {m["topic"] for mods in app_mod.DEEP_MODULES_V6.values() for m in mods}
    domain_of = {m["topic"]: d for d, mods in app_mod.DEEP_MODULES_V6.items() for m in mods}
    maps = {x["topic"] for x in data.ANATOMY_ATLAS_V97}
    by_topic, by_map, groups, by_staging = {}, {}, {}, {}
    for p in pictures:
        missing = [t for t in p["topics"] if t not in topics] + [t for t in p["maps"] if t not in maps]
        if missing:
            app.logger.warning("v104 picture %s: unknown topic or map %s", p["slug"], missing)
        links = [t for t in p["topics"] if t in topics]
        p["links"] = [{"topic": t, "domain": domain_of[t]} for t in links]
        for t in links:
            by_topic.setdefault(t, []).append(p)
        for t in p["maps"]:
            by_map.setdefault(t, []).append(p)
        groups.setdefault(p["region"], []).append(p)
        # "larynx|Glottis" = on /staging/larynx, right under the table with that title.
        # Other slots: T, N, N:<system key>, treatment.
        for t in p.get("staging", []):
            by_staging.setdefault(t, []).append(p)
    # Lead with the picture that names this topic first in its own list.
    for t, ps in by_topic.items():
        ps.sort(key=lambda p: p["topics"].index(t))
    app.jinja_env.globals.update(
        concept_pictures_v1040=lambda topic: by_topic.get(topic, []),
        map_pictures_v1040=lambda topic: by_map.get(topic, []),
        staging_pictures_v1040=lambda slug, where: by_staging.get(f"{slug}|{where}", []),
        picture_groups_v1040=groups,
        picture_total_v1040=len(pictures),
    )
    return {"pictures": len(pictures), "topics": len(by_topic), "maps": len(by_map)}
