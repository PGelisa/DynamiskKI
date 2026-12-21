"""Lager forsiden (index.html) og én side per område.

    python verktoy/lag_sider.py

Ressursene finnes automatisk. Skriptet leser alle HTML-filer i repoet og ser etter disse linjene i <head>:

    <meta name="dki-omrade" content="geofag2">          områdets id (se verktoy/ressurser.py). Flere med semikolon
    <meta name="dki-gruppe" content="Havet">            gruppe i området. Flere med semikolon, i samme rekkefølge
    <meta name="description" content="...">             én setning om ressursen (eller dki-beskrivelse)
    <meta name="dki-tittel" content="...">              valgfri. Ellers brukes <title>
    <meta name="dki-merke" content="2025">              valgfri merkelapp
    <meta name="dki-rekkefolge" content="20">           valgfri. Lavest kommer først
    <meta name="dki-skjul" content="ja">                filen vises ikke (utkast, undersider i et opplegg)

En HTML-fil uten dki-omrade havner under «Nytt, ikke sortert ennå» på forsiden.
GitHub Actions kjører skriptet ved hver endring (.github/workflows/oppdater-sider.yml).

Forsiden og de fleste områdesidene bruker fargeprofilen «PGelisa på tur» (felles/pgelisa/).
Geofag 2-siden bruker designprofilen til Jordens puls (felles/jordenspuls/). Fontene er selvhostet
(SIL Open Font License), og ingenting hentes fra eksterne tjenester.
Den gamle fillisten, som viser alle filer i repoet, ligger i filer.html.

Laget av Elisabeth Engum med kodestøtte fra KI-assistenten Claude (Anthropic), 2026.
"""
import html
import re
import sys
import urllib.parse
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROT / "verktoy"))
from ressurser import EKSTRA, OMRADER  # noqa: E402

IKKE_LES = {".git", ".github", "felles", "verktoy", "node_modules"}
NYTT = "Nytt, ikke sortert ennå"


def meta(tekst):
    """Alle <meta name=... content=...> i filen, uansett rekkefølge på attributtene."""
    ut = {}
    for tag in re.findall(r"<meta\b[^>]*>", tekst, re.I):
        n = re.search(r'name\s*=\s*"([^"]*)"', tag, re.I)
        c = re.search(r'content\s*=\s*"([^"]*)"', tag, re.I)
        if n and c:
            ut[n.group(1).strip().lower()] = html.unescape(c.group(1).strip())
    return ut


def finn_ressurser():
    """Leser alle HTML-filer og gir {område: {gruppe: [ressurs, ...]}} og listen over usorterte."""
    kjente = {o["id"] for o in OMRADER}
    sortert, usortert = {}, []
    # Mapper med disse navnene hoppes over, uansett hvor de ligger. Legg derfor ikke ressurser i en mappe som
    # heter verktoy eller felles (bruk for eksempel data/).
    filer = [p for p in ROT.rglob("*.html") if not (set(p.relative_to(ROT).parts) & IKKE_LES)]
    for p in sorted(filer):
        tekst = p.read_text(encoding="utf-8", errors="ignore")
        m = meta(tekst)
        if m.get("dki-generert") or m.get("dki-skjul"):
            continue
        sti = p.relative_to(ROT).as_posix()
        t = re.search(r"<title[^>]*>(.*?)</title>", tekst, re.I | re.S)
        tittel = m.get("dki-tittel") or (html.unescape(re.sub(r"\s+", " ", t.group(1)).strip()) if t else p.stem)
        r = dict(sti=sti, tittel=tittel,
                 tekst=m.get("dki-beskrivelse") or m.get("description", ""),
                 merker=[x.strip() for x in m.get("dki-merke", "").split(",") if x.strip()],
                 rekke=int(m.get("dki-rekkefolge", "1000") or 1000))
        omrader = [x.strip() for x in re.split(r"[,;]", m.get("dki-omrade", "")) if x.strip()]
        grupper = [x.strip() for x in m.get("dki-gruppe", "").split(";") if x.strip()] or ["Annet"]
        if not omrader or not set(omrader) & kjente:
            usortert.append(r)
            continue
        for i, o in enumerate(omrader):
            if o in kjente:
                sortert.setdefault(o, {}).setdefault(grupper[min(i, len(grupper) - 1)], []).append(r)
    for sti, o, g, tittel, tekst, merker in EKSTRA:
        if (ROT / sti).exists():
            sortert.setdefault(o, {}).setdefault(g, []).append(
                dict(sti=sti, tittel=tittel, tekst=tekst, merker=merker, rekke=1000))
    for grupper in sortert.values():
        for liste in grupper.values():
            liste.sort(key=lambda r: (r["rekke"], r["tittel"]))
    return sortert, usortert


def grupper_i(o, sortert):
    """Gruppene i et område i fast rekkefølge, med ukjente grupper til slutt."""
    funnet = sortert.get(o["id"], {})
    rekke = [g for g in o["grupper"] if g in funnet] + sorted(g for g in funnet if g not in o["grupper"])
    return [(g, funnet[g]) for g in rekke]


def kort(r, sti_til_rot=""):
    lapp = "".join(f'<span class="lapp">{E(m)}</span>' for m in r["merker"])
    href = sti_til_rot + urllib.parse.quote(r["sti"])
    return f'<li><a href="{E(href)}">{E(r["tittel"])}</a>{lapp}<p>{E(r["tekst"])}</p></li>'

E = html.escape

OM_TEKST = """<p>Dynamisk KI startet som en del av et Dekom-utviklingsprosjekt om kunstig intelligens i undervisningen, et samarbeid mellom Amalie Skram videregående skole og Universitetet i Bergen. Jeg var med i prosjektet fra 2024 til 2026.</p>
<p>Arbeidet har jeg tatt med meg videre. Her samler jeg ressursene, og flere av dem er i bruk i læringsaktiviteter. De første ble laget med Google Gemini og Perplexity høsten 2025, og de nyere er laget med Claude. KI har vært et verktøy i arbeidet, og jeg har laget og vurdert ressursene som faglærer.</p>"""


PROFIL_GEOFAG2 = {"geofag2"}     # områder som bruker designprofilen til Jordens puls


def side(tittel, innhold, profil="pgelisa", sti_til_rot=""):
    # Mikromerket fra «PGelisa på tur» (under 40 px) står i toppfeltet på sidene i den profilen
    logo = (f'<img class="logo" src="{sti_til_rot}felles/pgelisa/pgelisa-merke-mikro.svg" alt="" width="36" height="36">'
            if profil == "pgelisa" else "")
    return f"""<!DOCTYPE html>
<html lang="nb">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(tittel)}</title>
<link rel="stylesheet" href="{sti_til_rot}felles/{profil}/fonter.css">
<link rel="stylesheet" href="{sti_til_rot}felles/{profil}/stil.css">
<link rel="icon" href="{sti_til_rot}felles/pgelisa/pgelisa-merke-mikro.svg" type="image/svg+xml">
<meta name="dki-generert" content="ja">
</head>
<body>
<a class="hopp" href="#innhold">Hopp til innholdet</a>
<header class="topp"><div class="topp-indre">
<a class="merke merke-navn" href="{sti_til_rot}index.html">{logo}Dynamisk KI</a>
<span class="pakke undertittel">Ressurser til undervisning, laget med KI</span>
</div></header>
<main id="innhold">
{innhold}
</main>
<footer><div class="bunn-indre">
<p>Innholdet er laget av Elisabeth Engum og er lisensiert under <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.no" rel="license">CC BY-NC-SA 4.0</a>. Ressursene er laget med hjelp av KI-tjenestene Google Gemini, Perplexity og Claude.</p>
<p><a href="{sti_til_rot}filer.html">Alle filer i samlingen</a> · <a href="https://github.com/PGelisa/DynamiskKI">Kildekoden på GitHub</a></p>
</div></footer>
</body>
</html>
"""


def antall(o, sortert):
    return sum(len(r) for _, r in grupper_i(o, sortert))


def forside(sortert, usortert):
    knapper = "\n".join(
        f'<li><a class="knapp" href="{o["id"]}.html">'
        f'<span class="ikon" aria-hidden="true">{o["ikon"]}</span>'
        f'<span class="knapp-tittel">{E(o["tittel"])}</span>'
        f'<span class="knapp-tekst">{E(o["ingress"])}</span>'
        f'<span class="knapp-antall">{antall(o, sortert)} {"ressurs" if antall(o, sortert) == 1 else "ressurser"}</span></a></li>'
        for o in OMRADER if antall(o, sortert))
    nytt = ""
    if usortert:
        nytt = (f'<section aria-labelledby="nytt-tittel"><h2 id="nytt-tittel">{NYTT}</h2>\n'
                '<p>Disse filene mangler linjen <code>dki-omrade</code> og er ikke sortert inn i et område ennå.</p>\n'
                '<ul class="ressurser">\n' + "\n".join(kort(r) for r in usortert) + "\n</ul></section>")
    innhold = f"""<h1>Dynamisk KI</h1>
<p class="ingress">Animasjoner, interaktive modeller, oppgaver og undervisningsopplegg laget med kunstig intelligens, fritt tilgjengelig for undervisning.</p>
<ul class="knapper">
{knapper}
</ul>
{nytt}
<section class="om" aria-labelledby="om-tittel">
<h2 id="om-tittel">Om samlingen</h2>
{OM_TEKST}
</section>"""
    return side("Dynamisk KI", innhold)


def omradeside(o, sortert):
    deler = [f'<h2>{E(g)}</h2>\n<ul class="ressurser">\n' + "\n".join(kort(r) for r in liste) + "\n</ul>"
             for g, liste in grupper_i(o, sortert)]
    innhold = (f'<nav class="sti" aria-label="Brødsmuler"><a href="index.html">Forside</a> / {E(o["tittel"])}</nav>\n'
               f'<h1><span class="ikon" aria-hidden="true">{o["ikon"]}</span> {E(o["tittel"])}</h1>\n'
               f'<p class="ingress">{E(o["ingress"])}</p>\n' + "\n".join(deler))
    profil = "jordenspuls" if o["id"] in PROFIL_GEOFAG2 else "pgelisa"
    return side(f'{o["tittel"]} · Dynamisk KI', innhold, profil)


def main():
    sortert, usortert = finn_ressurser()
    (ROT / "index.html").write_text(forside(sortert, usortert), encoding="utf-8")
    for o in OMRADER:
        (ROT / f'{o["id"]}.html').write_text(omradeside(o, sortert), encoding="utf-8")
    n = sum(antall(o, sortert) for o in OMRADER)
    print(f"Laget index.html og {len(OMRADER)} områdesider. {n} plasseringer, {len(usortert)} usorterte filer.")
    for r in usortert:
        print("  usortert:", r["sti"])


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    main()
