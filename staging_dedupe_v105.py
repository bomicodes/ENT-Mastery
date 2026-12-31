"""v105: oropharynx staging is taught once, on /staging/oropharynx. The HPV and tonsil topic
pages repeated the full node table; they now keep the key point and send the reader there."""

CUTS = [
    ("HPV-Associated Oropharyngeal SCC", "workup", "**Current evidence**: AJCC 9th Edition is now",
     "N-categories or stage groups. ",
     "**Staging**: use AJCC Version 9 for diagnoses from January 1, 2026. The change to know is extranodal "
     "extension: it now raises N by one level, both clinically and pathologically. The full T, N and stage tables "
     "are on the H&N Staging page for Oropharynx. Record the edition you used. "),
    ("HPV-Associated Oropharyngeal SCC", "teach", "**Current evidence**: edition check before stage assignment",
     "never as the current answer. ", ""),
    ("Tonsil SCC", "workup", "**Staging**: AJCC 9 is now", "nodal categories or stage groups. ",
     "**Staging**: HPV-associated tumors use AJCC Version 9. Tumors that are p16-negative, untested or discordant "
     "use AJCC 8. Both tables are on the H&N Staging page for Oropharynx. "),
]


def install_staging_dedupe_v105(app_mod):
    done, missed = [], []
    for topic, field, start, end, new in CUTS:
        for mods in app_mod.DEEP_MODULES_V6.values():
            for m in mods:
                if m["topic"] != topic:
                    continue
                text = m.get(field) or ""
                i = text.find(start)
                j = text.find(end, i) if i >= 0 else -1
                if j < 0:
                    missed.append((topic, field))
                    continue
                m[field] = text[:i] + new + text[j + len(end):]
                done.append((topic, field))
    return {"done": done, "missed": missed}
