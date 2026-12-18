"""Lager forsiden (index.html) og én side per område fra verktoy/ressurser.py.

    python verktoy/lag_sider.py

Forsiden og de fleste områdesidene bruker fargeprofilen «PGelisa på tur» (felles/pgelisa/).
Geofag 2-siden bruker designprofilen til Jordens puls (felles/jordenspuls/). Fontene er selvhostet
(SIL Open Font License), og ingenting hentes fra eksterne tjenester.
Den gamle fillisten, som viser alle filer i repoet, ligger i filer.html.

Laget av Elisabeth Engum med kodestøtte fra KI-assistenten Claude (Anthropic), 2026.
"""
import html
import sys
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROT / "verktoy"))
from ressurser import OMRADER  # noqa: E402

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


def antall(omr):
    return sum(len(r) for _, r in omr["grupper"])


def forside():
    knapper = "\n".join(
        f'<li><a class="knapp" href="{o["id"]}.html">'
        f'<span class="ikon" aria-hidden="true">{o["ikon"]}</span>'
        f'<span class="knapp-tittel">{E(o["tittel"])}</span>'
        f'<span class="knapp-tekst">{E(o["ingress"])}</span>'
        f'<span class="knapp-antall">{antall(o)} {"ressurs" if antall(o) == 1 else "ressurser"}</span></a></li>'
        for o in OMRADER)
    innhold = f"""<h1>Dynamisk KI</h1>
<p class="ingress">Animasjoner, interaktive modeller, oppgaver og undervisningsopplegg laget med kunstig intelligens, fritt tilgjengelig for undervisning.</p>
<ul class="knapper">
{knapper}
</ul>
<section class="om" aria-labelledby="om-tittel">
<h2 id="om-tittel">Om samlingen</h2>
{OM_TEKST}
</section>"""
    return side("Dynamisk KI", innhold)


def omradeside(o):
    deler = []
    for gruppe, ressurser in o["grupper"]:
        rader = []
        for sti, tittel, tekst, merker in ressurser:
            lapp = "".join(f'<span class="lapp">{E(m)}</span>' for m in merker)
            rader.append(f'<li><a href="{E(sti)}">{E(tittel)}</a>{lapp}<p>{E(tekst)}</p></li>')
        deler.append(f'<h2>{E(gruppe)}</h2>\n<ul class="ressurser">\n' + "\n".join(rader) + "\n</ul>")
    innhold = (f'<nav class="sti" aria-label="Brødsmuler"><a href="index.html">Forside</a> / {E(o["tittel"])}</nav>\n'
               f'<h1><span class="ikon" aria-hidden="true">{o["ikon"]}</span> {E(o["tittel"])}</h1>\n'
               f'<p class="ingress">{E(o["ingress"])}</p>\n' + "\n".join(deler))
    profil = "jordenspuls" if o["id"] in PROFIL_GEOFAG2 else "pgelisa"
    return side(f'{o["tittel"]} · Dynamisk KI', innhold, profil)


def main():
    (ROT / "index.html").write_text(forside(), encoding="utf-8")
    for o in OMRADER:
        (ROT / f'{o["id"]}.html').write_text(omradeside(o), encoding="utf-8")
    # sjekk at alle stier finnes
    mangler = [s for o in OMRADER for _, r in o["grupper"] for s, *_ in r if not (ROT / s).exists()]
    if mangler:
        print("Finnes ikke:", *mangler, sep="\n  ")
    print("Laget index.html og", ", ".join(f'{o["id"]}.html' for o in OMRADER))


if __name__ == "__main__":
    main()
