#!/usr/bin/env python3
"""Baut galerie.html: alle Stile mit Live-Vorschau, Suche und Kategorienfilter.

  galerie.py                      schreibt <repo>/galerie.html
  galerie.py --wurzel <repo>      anderer Bibliotheksordner
  galerie.py --ausgabe <datei>    andere Zieldatei (im Bibliotheksordner, wegen der relativen Pfade)

Nur Python-Standardbibliothek. Alle Werte aus meta.json werden als Text maskiert.
Lizenz: MIT.
"""
import argparse
import html
import json
import re
import sys
from pathlib import Path

SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

SEITE = """<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Stil-Bibliothek: Galerie</title>
<style>
*{box-sizing:border-box;margin:0}
body{font:16px/1.5 system-ui,sans-serif;background:#f5f5f3;color:#17171a;padding:1.5rem}
h1{font-size:1.6rem;margin-bottom:.75rem}
.filter{display:flex;flex-wrap:wrap;gap:.5rem;margin-bottom:1.25rem;align-items:center}
input{font:inherit;padding:.45rem .7rem;border:1px solid #999;border-radius:6px;flex:1 1 220px;max-width:340px;min-width:0}
button{font:inherit;font-size:.9rem;padding:.35rem .75rem;border:1px solid #999;border-radius:999px;background:#fff;color:inherit;cursor:pointer}
button[aria-pressed=true]{background:#17171a;border-color:#17171a;color:#fff}
.gitter{display:grid;gap:1.25rem;grid-template-columns:repeat(auto-fill,minmax(min(100%,320px),1fr))}
.karte{background:#fff;border:1px solid #ddd;border-radius:10px;overflow:hidden}
.karte[hidden]{display:none}
.vorschau{display:block;position:relative;aspect-ratio:4/3;overflow:hidden;border-bottom:1px solid #ddd}
.vorschau iframe{position:absolute;top:0;left:0;width:400%;height:400%;border:0;transform:scale(.25);transform-origin:0 0;pointer-events:none}
.text{padding:.9rem}
h2{font-size:1.05rem}
.text p{font-size:.9rem;color:#4a4a50;margin:.25rem 0 .5rem}
.text a{font-size:.9rem;margin-right:1rem;color:#1747a6}
code{font-size:.85rem}
#leer[hidden]{display:none}
</style></head><body>
<h1>Stil-Bibliothek: __ANZAHL__ Stile</h1>
<div class="filter">
<input type="search" id="suche" placeholder="Suchen: Name oder Schlagwort" aria-label="Suchen">
__KNOEPFE__
</div>
<p id="leer" hidden>Kein Stil passt zur Auswahl.</p>
<div class="gitter">
__KARTEN__
</div>
<script>
const karten=[...document.querySelectorAll('.karte')],suche=document.getElementById('suche'),knoepfe=[...document.querySelectorAll('button[data-kategorie]')];
function filtern(){
  const q=suche.value.trim().toLowerCase(),k=(knoepfe.find(b=>b.getAttribute('aria-pressed')==='true')||{dataset:{}}).dataset.kategorie;
  let sichtbar=0;
  for(const c of karten){
    const passt=c.dataset.suche.includes(q)&&(!k||c.dataset.kategorien.split('|').includes(k));
    c.hidden=!passt;if(passt)sichtbar++;
  }
  document.getElementById('leer').hidden=sichtbar>0;
}
suche.addEventListener('input',filtern);
for(const b of knoepfe)b.addEventListener('click',()=>{
  const an=b.getAttribute('aria-pressed')!=='true';
  for(const x of knoepfe)x.setAttribute('aria-pressed','false');
  b.setAttribute('aria-pressed',String(an));filtern();
});
</script>
</body></html>
"""


def stile_lesen(wurzel):
    stile = []
    for ordner in sorted((wurzel / "stile").iterdir()):
        meta = ordner / "meta.json"
        if not ordner.is_dir() or not SLUG_RE.match(ordner.name) or not meta.is_file():
            continue
        daten = json.loads(meta.read_text(encoding="utf-8"))
        daten["slug"] = ordner.name
        stile.append(daten)
    return stile


def karte(stil):
    e = html.escape
    slug = stil["slug"]
    name = e(stil["name"])
    suche = " ".join([stil["name"], slug, stil["beschreibung"], *stil["schlagworte"]]).lower()
    hinweis = " (Gegenbeispiel)" if stil.get("gegenbeispiel") else ""
    return (
        f'<article class="karte" data-suche="{e(suche)}" data-kategorien="{e("|".join(stil["kategorien"]))}">\n'
        f'<a class="vorschau" href="stile/{slug}/beispiel.html" aria-label="Beispielseite {name}">'
        f'<iframe src="stile/{slug}/beispiel.html" title="Vorschau {name}" loading="lazy" sandbox="allow-same-origin" tabindex="-1"></iframe></a>\n'
        f'<div class="text"><h2>{name}{hinweis}</h2><p>{e(stil["beschreibung"])}</p>'
        f'<p><code>{slug}</code></p>'
        f'<a href="stile/{slug}/beispiel.html">Beispielseite</a><a href="stile/{slug}/STIL.md">Regeln</a></div>\n'
        "</article>"
    )


def bauen(wurzel):
    stile = stile_lesen(wurzel)
    liste = json.loads((wurzel / "kategorien.json").read_text(encoding="utf-8"))["kategorien"]
    benutzt = {k for s in stile for k in s["kategorien"]}
    knoepfe = "\n".join(
        f'<button type="button" data-kategorie="{html.escape(k)}" aria-pressed="false">{html.escape(k)}</button>'
        for k in liste
        if k in benutzt
    )
    # Karten zuletzt einsetzen, damit Platzhaltertext aus meta.json nicht ersetzt wird.
    return (
        SEITE.replace("__ANZAHL__", str(len(stile)))
        .replace("__KNOEPFE__", knoepfe)
        .replace("__KARTEN__", "\n".join(karte(s) for s in stile))
    )


def main(argv=None):
    parser = argparse.ArgumentParser(description="Galerie der Stile als HTML-Datei bauen.")
    parser.add_argument("--wurzel", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--ausgabe", type=Path)
    args = parser.parse_args(argv)
    ziel = args.ausgabe or args.wurzel / "galerie.html"
    ziel.write_text(bauen(args.wurzel), encoding="utf-8")
    print(f"Geschrieben: {ziel}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
