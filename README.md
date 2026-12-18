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
| `verktoy/` | `ressurser.py` (hva som vises hvor) og `lag_sider.py` (lager forsiden og områdesidene) |

## Slik legger du til eller fjerner en ressurs

1. Legg filen i riktig mappe.
2. Legg den til i `verktoy/ressurser.py`, med tittel, én setning om hva den er, og eventuelt merkelapper.
3. Kjør `python verktoy/lag_sider.py`.

Merkelappen «2025» viser ressurser fra første runde (Gemini og Perplexity) som skal vurderes.

## Fra geo-ideer til Dynamisk KI

Nye opplegg lages i det private repoet geo-ideer. Når et opplegg er ferdig, lages en offentlig utgave uten løsningsforslag inn i `opplegg/<dato-tema>/`. For Nazaré-opplegget er kommandoen, kjørt fra mappen i geo-ideer:

```bash
python skript/lag_html.py --publiser ../../dynamiskki/opplegg/2026-12-nazare-bolger
```

Flytter du en ressurs som er i bruk, legger du igjen en liten side på den gamle adressen som sender videre til den nye.
