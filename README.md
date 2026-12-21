# Dynamisk KI

Ressurser til undervisning laget med kunstig intelligens: animasjoner, interaktive modeller, oppgaver og hele undervisningsopplegg. Sidene publiseres med GitHub Pages. Innholdet er laget av Elisabeth Engum og er lisensiert under CC BY-NC-SA 4.0.

Samlingen startet som en del av et Dekom-utviklingsprosjekt om KI i undervisningen, et samarbeid mellom Amalie Skram videregående skole og Universitetet i Bergen (2024–2026), og har levd videre etterpå.

## Oppbygging

| Fil eller mappe | Hva |
|---|---|
| `index.html` | Forsiden med store knapper for hvert område |
| `geofag2.html`, `geografi.html`, `sosialpedagogikk.html`, `undervisningsopplegg.html`, `opplegg.html` | Én side per område |
| `filer.html` | Den gamle fillisten, som viser alle filer i repoet |
| `JordensPuls/`, `Geografi/`, `SosPed/`, `Undervisningsopplegg/` | Ressursene. Adressene endres ikke, fordi mange er lenket fra itslearning |
| `opplegg/` | Ferdige opplegg flyttet hit fra arbeidsrepoet geo-ideer (uten løsningsforslag) |
| `felles/pgelisa/` | Fargeprofilen «PGelisa på tur» med fontene Bricolage Grotesque og Atkinson Hyperlegible. Brukes på forsiden og de fleste områdesidene |
| `felles/jordenspuls/` | Designprofilen til Jordens puls med fontene Source Sans 3 og Source Serif 4. Brukes på Geofag 2-siden |
| `verktoy/` | `ressurser.py` (områdene og rekkefølgen på gruppene) og `lag_sider.py` (finner ressursene og lager forsiden og områdesidene) |
| `.github/workflows/oppdater-sider.yml` | Kjører `lag_sider.py` automatisk ved hver endring på `main` |

## Slik legger du til en ressurs

Forsiden og områdesidene lages automatisk. Når en HTML-fil kommer inn på `main`, kjører GitHub Actions `verktoy/lag_sider.py`, oppdaterer sidene og committer dem. Etter et minutt eller to er den nye ressursen på siden.

1. Legg inn disse linjene i `<head>` i HTML-filen, gjerne rett etter `<meta charset="utf-8">`:

   ```html
   <meta name="dki-omrade" content="geofag2">
   <meta name="dki-gruppe" content="Havet">
   <meta name="description" content="Én setning om hva ressursen er.">
   ```

2. Last opp filen til riktig mappe, for eksempel rett i nettleseren på github.com («Add file» → «Upload files»). Ikke bruk mapper som heter `verktoy` eller `felles`, for de hoppes over. Verktøy for elevene kan ligge i `JordensPuls/data/`.

Områdene er `geofag2`, `opplegg`, `geografi`, `sosialpedagogikk` og `undervisningsopplegg`. Gruppene i hvert område står i `verktoy/ressurser.py`. Skriver du en ny gruppe, kommer den til slutt i området.

Valgfrie linjer:

| Linje | Hva den gjør |
|---|---|
| `<meta name="dki-tittel" content="...">` | Tittel på forsiden. Ellers brukes `<title>` |
| `<meta name="dki-merke" content="2025">` | Merkelapp ved tittelen |
| `<meta name="dki-rekkefolge" content="20">` | Plassering i gruppen. Lavest kommer først |
| `<meta name="dki-skjul" content="ja">` | Filen vises ikke, for eksempel utkast eller undersider i et opplegg |

En ressurs kan stå i flere områder. Skill da med semikolon i begge linjene, i samme rekkefølge, for eksempel `content="opplegg; geofag2"` og `content="Geofag 2; Havet"`.

En HTML-fil uten `dki-omrade` vises under «Nytt, ikke sortert ennå» på forsiden, så du ser at den mangler plass. For et helt opplegg i en egen mappe er det bare `index.html` som skal ha linjene. Undersidene får `dki-skjul`.

Filer som ikke er HTML (for eksempel `karbonkretslop.svg`), legges inn i listen `EKSTRA` i `verktoy/ressurser.py`.

For å fjerne en ressurs sletter du filen, eller du gir den `dki-skjul`.

Vil du se resultatet før du laster opp, kan du kjøre `python verktoy/lag_sider.py` på egen maskin.

## Fra geo-ideer til Dynamisk KI

Nye opplegg lages i det private repoet geo-ideer. Når et opplegg er ferdig, lages en offentlig utgave uten løsningsforslag inn i `opplegg/<dato-tema>/`. For Nazaré-opplegget er kommandoen, kjørt fra mappen i geo-ideer:

```bash
python skript/lag_html.py --publiser ../../dynamiskki/opplegg/2026-12-nazare-bolger
```

Flytter du en ressurs som er i bruk, legger du igjen en liten side på den gamle adressen som sender videre til den nye.
