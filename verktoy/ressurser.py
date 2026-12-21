"""Områdene på forsiden av Dynamisk KI.

Selve ressursene står IKKE her lenger. Hver HTML-fil forteller selv hvor den hører hjemme, med
linjer i <head> (se README):

    <meta name="dki-omrade" content="geofag2">
    <meta name="dki-gruppe" content="Havet">
    <meta name="description" content="Én setning om hva ressursen er.">

Her står bare områdene (knappene på forsiden) og rekkefølgen på gruppene i hvert område.
Grupper som ikke står i listen, kommer til slutt, i alfabetisk rekkefølge.
Filer som ikke er HTML (for eksempel SVG), legges inn i EKSTRA.
"""

OMRADER = [
    {
        "id": 'geofag2',
        "ikon": '🌍',
        "tittel": 'Geofag 2',
        "ingress": 'Interaktive modeller, oppgaver og prøvetrening til læreboken Jordens puls.',
        "grupper": ['Prøvetrening og repetisjon', 'Stråling, temperatur og ozon', 'Fuktighet, skyer og nedbør', 'Vind og sirkulasjon', 'Værsystemer og værvarsling', 'Havet', 'Klima'],
    },
    {
        "id": 'opplegg',
        "ikon": '🌊',
        "tittel": 'Opplegg om aktuelle hendelser',
        "ingress": 'Ferdige opplegg bygd på ekte vær- og havhendelser, med bakgrunnstekst, figurer og oppgaver.',
        "grupper": ['Geofag 2'],
    },
    {
        "id": 'geografi',
        "ikon": '🗺️',
        "tittel": 'Geografi Vg1',
        "ingress": 'Repetisjon og quiz til geografi på Vg1.',
        "grupper": ['Vær og klima'],
    },
    {
        "id": 'sosialpedagogikk',
        "ikon": '💬',
        "tittel": 'Sosialpedagogisk rådgivning',
        "ingress": 'Ressurser til samtaler om psykisk helse og trivsel i skolen.',
        "grupper": ['Samtaleverktøy'],
    },
    {
        "id": 'undervisningsopplegg',
        "ikon": '🧭',
        "tittel": 'Undervisningsopplegg med KI',
        "ingress": 'Hele undervisningsopplegg utviklet med KI som verktøy og kvalitetssikret av faglærer.',
        "grupper": ['Opplegg'],
    },
]

# Ressurser som ikke er HTML og derfor ikke kan ha meta-linjer: (sti, område, gruppe, tittel, beskrivelse, merker)
EKSTRA = [
    ('karbonkretslop.svg', 'geofag2', 'Klima', 'Karbonkretsløpet', 'Figur av karbonkretsløpet.', ['2025']),
]
