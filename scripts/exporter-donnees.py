#!/usr/bin/env python3
"""Exporte le corpus embarqué de l'Atlas (Python 3, bibliothèque standard).

Usage depuis la racine du dépôt : python3 scripts/exporter-donnees.py
Source unique : docs/index.html. N'exécute pas le JavaScript.
Les exports ne modifient pas le HTML.
"""
import csv
import json
from pathlib import Path
import re
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "donnees"
HTML = ROOT / "docs" / "index.html"
data_match = re.search(r"^const DATA=(.*);\s*$", HTML.read_text(encoding="utf-8"), flags=re.M)
if not data_match:
    raise SystemExit("Objet DATA introuvable ; vérifier la structure du HTML.")
data = json.loads(data_match[1])

def jsoncell(value):
    if value is None:
        return ""
    if isinstance(value, (list, dict, bool)):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    return value

def write_csv(name, rows, leading=()):
    rows = list(rows)
    columns = list(dict.fromkeys([*leading, *(key for row in rows for key in row)]))
    if not columns:
        raise ValueError(f"Aucune colonne dans {name}")
    path = OUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        writer.writerows({k: jsoncell(v) for k, v in row.items()} for row in rows)
    # Contrôle du nombre de lignes après relecture du CSV.
    with path.open(encoding="utf-8", newline="") as stream:
        assert len(list(csv.DictReader(stream))) == len(rows), name
    print(f"{name}: {len(rows)} lignes")

OUT.mkdir(exist_ok=True)
(OUT / "corpus.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
assert json.loads((OUT / "corpus.json").read_text(encoding="utf-8")) == data

authors=data["authors"]
author_ids={a["id"] for a in authors}
traditions={t["id"] for g in data["traditionGroups"] for t in g["items"]}
domains={d["id"] for g in data["domainGroups"] for d in g["items"]}
concepts={c["id"] for c in data["concepts"]}
stages={s["id"] for s in data["conceptStages"]}
assert len(author_ids)==len(authors)
assert len(traditions)==sum(len(g["items"]) for g in data["traditionGroups"])
assert len(domains)==sum(len(g["items"]) for g in data["domainGroups"])
assert len(concepts)==len(data["concepts"]) and len(stages)==len(data["conceptStages"])
assert all({l["a"],l["b"]}<=author_ids for l in data["links"])
assert all(r["id"] in traditions for a in authors for r in a["traditions"])
assert all(r["id"] in domains for a in authors for r in a["domains"])
assert all(s["concept"] in concepts and set(s["authors"])<=author_ids for s in data["conceptStages"])
assert all({l["a"],l["b"]}<=stages for l in data["conceptLinks"])
assert all({l["a"],l["b"]}<=concepts for l in data["conceptCross"])
assert all(p["id"] in author_ids for key in ("epistemicPositions","epistemicThemes","epistemicAudit") for p in data[key])
assert set(data["epistemicPending"])<=author_ids
assert set(data["epistemicEvidence"])<=author_ids
assert {a["id"] for a in data["epistemicThemes"]}==author_ids
print("Contrôles de références croisées : OK")

write_csv("csv/auteurs.csv",
          ({k:v for k,v in a.items() if k not in ("traditions","domains")} for a in authors),
          ("id","name","surname","givenNames","surnameSort","year","work","desc","place","culturalContexts","culturalAreaIds"))
write_csv("csv/relations-auteurs.csv", data["links"], ("a","b","type","note","source","sources"))
write_csv("csv/aires-culturelles.csv", data["culturalAreas"], ("id","name","contexts"))
write_csv("csv/super-familles-traditions.csv", ({k:v for k,v in g.items() if k!="items"} for g in data["traditionGroups"]), ("id","name","color"))
write_csv("csv/traditions.csv", ({"groupId":g["id"],**t} for g in data["traditionGroups"] for t in g["items"]), ("id","groupId","name","nature","definition","references"))
write_csv("csv/rattachements-traditions.csv", ({"authorId":a["id"],"authorName":a["name"],"traditionId":r["id"],**{k:v for k,v in r.items() if k!="id"}} for a in authors for r in a["traditions"]), ("authorId","authorName","traditionId","status","reason","reference","references","witnesses"))
write_csv("csv/grands-domaines.csv", ({k:v for k,v in g.items() if k!="items"} for g in data["domainGroups"]), ("id","name","color"))
write_csv("csv/sous-domaines.csv", ({"groupId":g["id"],**t} for g in data["domainGroups"] for t in g["items"]), ("id","groupId","name"))
write_csv("csv/rattachements-domaines.csv", ({"authorId":a["id"],"authorName":a["name"],"domainId":r["id"],**{k:v for k,v in r.items() if k!="id"}} for a in authors for r in a["domains"]), ("authorId","authorName","domainId","reason","reference","references"))
for key,name,columns in [
    ("conceptThemes","themes-concepts",("id","name","question","color")),
    ("concepts","concepts",("id","theme","name","question","desc")),
    ("conceptStages","formulations-concepts",("id","concept","authors","year","term","work","definition","sources")),
    ("conceptLinks","relations-formulations",("a","b","type","note","sources")),
    ("conceptCross","articulations-concepts",("a","b","type","note","sources")),
    ("epistemicPositions","positionnements-structures-actions-methodes",("id","x","method","work","reason","methodNote","source")),
    ("epistemicThemes","positionnements-echelles-temporalites-finalites",("id","scale","time","purpose","scaleNote","purposeNote","work","source")),
    ("epistemicAudit","audit-positionnements",("id","map","before","after","changed","comparison","reason","scope","source","sources")),
]:
    write_csv(f"csv/{name}.csv",data[key],columns)
write_csv("csv/liens-auteurs-formulations.csv", ({"stageId":s["id"],"authorId":a} for s in data["conceptStages"] for a in s["authors"]), ("stageId","authorId"))
write_csv("csv/abstentions-epistemologiques.csv", ({"id":a,**p} for a,p in data["epistemicPending"].items()), ("id","methods","scales"))
write_csv("csv/sources-epistemologiques.csv", ({"id":a,"url":url} for a,url in data["epistemicEvidence"].items()), ("id","url"))
for key,name in [("sources","references-orientation"),("conceptSources","references-concepts")]:
    write_csv(f"csv/{name}.csv", (dict(zip(("reference","url","commentaire"),v)) for v in data[key]), ("reference","url","commentaire"))
for key,name in [("families","familles-anciennes"),("superFamilies","super-familles-anciennes"),("epistemicFamilyAudit","audit-familles-anciennes")]:
    write_csv(f"historique/{name}.csv",data[key], ("id","name"))

print("\nSynthèse :")
print(len(authors),"auteurs ;",len(data["links"]),"relations ;",len(traditions),"traditions ;",len(domains),"sous-domaines")
print("Traditions :",dict(Counter(r["status"] for a in authors for r in a["traditions"])))
print("Attributions domaines :",sum(len(a["domains"]) for a in authors))
print("Auteurs sans A/F :",sum(not any(r["status"] in ("A","F") for r in a["traditions"]) for a in authors))
for key in ("links","conceptLinks","conceptCross"):
    print(key,"avec source explicite :",sum(bool(v.get("source") or v.get("sources")) for v in data[key]),"/",len(data[key]))
