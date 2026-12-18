"""Hva som vises på forsiden og områdesidene i Dynamisk KI.

Rediger listene her og kjør `python verktoy/lag_sider.py` for å lage sidene på nytt.
Hver ressurs: (sti, tittel, kort beskrivelse, merkelapper). Merkelappen «2025» viser at ressursen
er fra første runde (laget med Gemini og Perplexity) og bør vurderes.

Stiene endres ikke, slik at lenker fra itslearning fortsatt virker.
"""

OMRADER = [
    {
        "id": "geofag2",
        "ikon": "🌍",
        "tittel": "Geofag 2",
        "ingress": "Interaktive modeller, oppgaver og prøvetrening til læreboka Jordens puls.",
        "grupper": [
            ("Prøvetrening og repetisjon", [
                ("JordensPuls/Provetrening/Provetrening_kap1-8.html", "Prøvetrening kapittel 1–8", "Oppgaver med figurer og fasit før prøven i kapittel 1–8.", []),
                ("JordensPuls/Provetrening/Oveprove_kap9-14.html", "Øveprøve kapittel 9–14", "Øveprøve med figurer fra ekte værsituasjoner.", []),
                ("JordensPuls/Provetrening/Gjennomgang_kap9-14.html", "Gjennomgang av prøven i kapittel 9–14", "Gjennomgang og løsningsforslag etter prøven.", []),
                ("JordensPuls/Repetisjon_kap9-14.html", "Repetisjon kapittel 9–14", "Repetisjon av atmosfære- og værkapitlene.", []),
                ("Geofag2Quiz.html", "Mestermøte: den store avslutningsquizen", "Lagquiz med kategorier og poeng til siste time.", []),
                ("JordensPuls/Viva-voce/Viva_voce_kap3_straaling.html", "Viva voce, kapittel 3: Stråling", "Forberedelse til muntlig samtale om stråling.", []),
            ]),
            ("Stråling, temperatur og ozon", [
                ("JordensPuls/TemperaturOppgaver.html", "Quiz: Temperatur og klima", "Flervalgsoppgaver om temperatur.", ["2025"]),
                ("JordensPuls/atmosfaere/tempGradienter.html", "Atmosfæriske temperaturgradienter", "Interaktiv figur av temperaturen i atmosfærens lag.", ["2025"]),
                ("ozon.html", "Dynamisk modell av ozonlaget", "Modell av hvordan ozon dannes og brytes ned.", ["2025"]),
                ("ozonProsess.html", "Ozonlagets livssyklus", "Animasjon av ozonprosessene.", ["2025"]),
                ("naturligOzon.html", "Ozonlagets dannelse", "Animasjon av naturlig ozondannelse.", ["2025"]),
                ("KFKnedbrytning.html", "KFK og nedbryting av ozon", "Animert syklus for hvordan KFK bryter ned ozon.", ["2025"]),
            ]),
            ("Fuktighet, skyer og nedbør", [
                ("JordensPuls/vannmetning.html", "Temperatur og vanndamp", "Sammenhengen mellom temperatur og metningsdamptrykk.", ["2025"]),
                ("JordensPuls/SkyOppgaver.html", "Quiz: Skyer og nedbør", "Flervalgsoppgaver om skyer og nedbør.", ["2025"]),
                ("JordensPuls/nedborstyper.html", "Infografikk om nedbørstyper", "Frontnedbør, orografisk og konvektiv nedbør.", ["2025"]),
            ]),
            ("Vind og sirkulasjon", [
                ("JordensPuls/VindOppgaver.html", "Quiz: Vind", "Flervalgsoppgaver om vind og krefter.", ["2025"]),
                ("JordensPuls/GlobalAtmoSirk.html", "Atmosfærisk sirkulasjon", "Dynamisk infografikk om den globale sirkulasjonen.", ["2025"]),
                ("JordensPuls/kap11_oppgaver.html", "Quiz: Sirkulasjon i atmosfæren", "Oppgaver til kapittel 11.", ["2025"]),
                ("JordensPuls/rossbybolger_oppstar.html", "Slik oppstår Rossby-bølger", "Interaktiv forklaring av Rossby-bølger.", []),
                ("JordensPuls/konvergens_divergens_rossby.html", "Fra bølge i høyden til vær ved bakken", "Konvergens og divergens i Rossby-bølger og lavtrykk ved bakken.", []),
            ]),
            ("Værsystemer og værvarsling", [
                ("JordensPuls/kap12_oppgaver.html", "Quiz: Fronter og sterke lavtrykk", "Oppgaver til kapittel 12.", ["2025"]),
                ("JordensPuls/Kap14_fraMaalingTilVarsel.html", "Fra måling til varsel", "14 interaktive modeller og quiz til kapittel 14 om værvarsling.", []),
                ("JordensPuls/vaervarsling.html", "Moderne værvarsling", "Interaktiv guide til værvarsling.", ["2025"]),
                ("JordensPuls/Perplex/vaervarsling-prosess/index.html", "Værvarsling, interaktiv læring", "Prosessen fra observasjon til varsel.", ["2025"]),
                ("JordensPuls/syklon_over_ekvator.html", "Syklon over ekvator?", "Elevoppgave om tvillingsyklonene og syklonen Bertrand i desember 2026.", []),
            ]),
            ("Havet", [
                ("opplegg/2026-12-nazare-bolger/index.html", "Kjempebølgene ved Nazaré", "Helt opplegg om storsjøen 20. desember 2026: bakgrunn, oppgaver og ekte varsler.", ["opplegg"]),
                ("JordensPuls/havvannskalkulator.html", "Havvannskalkulator", "Regn ut tetthet i havvann fra temperatur, salinitet og trykk (TEOS-10).", []),
                ("JordensPuls/havbølger-læringsapp/index.html", "Havbølger", "Læringsapp om havbølger.", ["2025"]),
                ("JordensPuls/vindBolger.html", "Hvordan vind skaper bølger", "Fra vind til bølger på havet.", ["2025"]),
            ]),
            ("Klima", [
                ("JordensPuls/klima/scenarier.html", "Framtidens klima: SSP-scenarioene", "Forstå klimascenarioene fra IPCC.", []),
                ("JordensPuls/klima/baerekraftigProblemlosning.html", "Bærekraftig problemløsning", "Arbeidsark om historiske løsninger som ble klimaproblemer.", []),
                ("karbonkretslop.svg", "Karbonkretsløpet", "Figur av karbonkretsløpet.", ["2025"]),
            ]),
        ],
    },
    {
        "id": "opplegg",
        "ikon": "🌊",
        "tittel": "Opplegg om aktuelle hendelser",
        "ingress": "Ferdige opplegg bygd på ekte vær- og havhendelser, med bakgrunnstekst, figurer og oppgaver.",
        "grupper": [
            ("Geofag 2", [
                ("opplegg/2026-12-nazare-bolger/index.html", "Kjempebølgene ved Nazaré, 20. desember 2026", "Hvorfor blir surfebølgene så store ved Nazaré? Dønning, bølgefysikk ved undervannskløfta, varsler fra ECMWF og IPMA, og kildekritikk av et Instagram-innlegg.", []),
            ]),
        ],
    },
    {
        "id": "geografi",
        "ikon": "🗺️",
        "tittel": "Geografi Vg1",
        "ingress": "Repetisjon og quiz til geografi på Vg1.",
        "grupper": [
            ("Vær og klima", [
                ("Geografi/VaerYtrekraftRepetisjon.html", "Repetisjon: vær, klima og ytre krefter", "Repetisjon før prøven.", []),
                ("Geografi/klimaendringerQuiz.html", "Quiz: Klimaendringer", "Quiz om klimaendringer.", []),
            ]),
        ],
    },
    {
        "id": "sosialpedagogikk",
        "ikon": "💬",
        "tittel": "Sosialpedagogisk rådgivning",
        "ingress": "Ressurser til samtaler om psykisk helse og trivsel i skolen.",
        "grupper": [
            ("Samtaleverktøy", [
                ("SosPed/samtalekort.html", "Samtalekort om følelser", "Kort som åpner for samtaler om følelser og hvordan vi bruker ord.", []),
            ]),
        ],
    },
    {
        "id": "undervisningsopplegg",
        "ikon": "🧭",
        "tittel": "Undervisningsopplegg med KI",
        "ingress": "Hele undervisningsopplegg utviklet med KI som verktøy og kvalitetssikret av faglærer.",
        "grupper": [
            ("Opplegg", [
                ("Undervisningsopplegg/opplegg.html", "Undervisningsopplegg laget med KI", "Samling av opplegg og om hvordan de er laget.", []),
                ("Undervisningsopplegg/UiB/eksterneFaktorer.html", "Tidsskalaer for eksterne klimapådrivere", "Glidebryter fra solflekker til kontinentaldrift.", []),
            ]),
        ],
    },
]
