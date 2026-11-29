---
version: alpha
name: PROSALE
description: >
  Bolt-inspirert designsystem for PROSALE (anleggsutstyr, maskinsalg, utleie,
  rådgivning, kjemi). Nesten svart blekk, lys fiolett-hvit flate og champagnegull
  som aksent. Tunge grotesk-overskrifter i Archivo. Ordmerket i Cinzel med
  fjellrekke er hentet som inspirasjon fra Zahlove-profilen.
colors:
  primary: "#04091A"
  ink: "#04091A"
  ink-raised: "#0C1428"
  paper: "#F8F6FE"
  paper-raised: "#FFFFFF"
  gold: "#D9B77A"
  gold-deep: "#8A6A2C"
  deep-sea: "#0F304A"
  steel: "#5A6278"
  line: "#E3E0EE"
  on-ink: "#F8F6FE"
  on-ink-muted: "#A3ABC2"
  on-gold: "#04091A"
typography:
  display:
    fontFamily: Archivo
    fontSize: 4rem
    fontWeight: 800
    lineHeight: 0.96
    letterSpacing: -0.03em
  h2:
    fontFamily: Archivo
    fontSize: 3.5rem
    fontWeight: 800
    lineHeight: 0.98
    letterSpacing: -0.025em
  h3:
    fontFamily: Archivo
    fontSize: 1.1875rem
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: -0.01em
  wordmark:
    fontFamily: Cinzel
    fontSize: 1.1875rem
    fontWeight: 500
    letterSpacing: 0.36em
  body-md:
    fontFamily: Geist
    fontSize: 1rem
    fontWeight: 400
    lineHeight: 1.6
  body-lg:
    fontFamily: Geist
    fontSize: 1.1875rem
    fontWeight: 400
    lineHeight: 1.55
  label-caps:
    fontFamily: Geist
    fontSize: 0.75rem
    fontWeight: 600
    letterSpacing: 0.22em
  spec-mono:
    fontFamily: JetBrains Mono
    fontSize: 0.8125rem
    fontWeight: 500
    fontFeature: "'tnum' 1"
rounded:
  sm: 6px
  md: 12px
  lg: 20px
  pill: 999px
spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 40px
  section: 120px
components:
  button-primary:
    backgroundColor: "{colors.gold}"
    textColor: "{colors.on-gold}"
    rounded: "{rounded.pill}"
    padding: 14px 24px
  button-primary-hover:
    backgroundColor: "{colors.paper-raised}"
    textColor: "{colors.ink}"
  button-secondary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-ink}"
    rounded: "{rounded.pill}"
    padding: 14px 24px
  card-light:
    backgroundColor: "{colors.paper-raised}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    padding: 28px
  card-dark:
    backgroundColor: "{colors.ink-raised}"
    textColor: "{colors.on-ink}"
    rounded: "{rounded.lg}"
    padding: 28px
  page:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.primary}"
  text-muted:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.steel}"
  link-on-light:
    backgroundColor: "{colors.paper-raised}"
    textColor: "{colors.gold-deep}"
  divider:
    backgroundColor: "{colors.line}"
    height: 1px
  caption-dark:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-ink-muted}"
  contour-line:
    backgroundColor: "{colors.deep-sea}"
    textColor: "{colors.gold}"
  tag:
    backgroundColor: "{colors.deep-sea}"
    textColor: "{colors.on-ink}"
    rounded: "{rounded.pill}"
    padding: 4px 10px
---

## Overview

PROSALE er en leverandør av anleggsutstyr: salg av nye og brukte maskiner,
utleie gjennom Workinn Rental, konsulentoppdrag, rengjøringskjemi for maskiner
og finansiering og forsikring gjennom samarbeidspartnere. Målet er salgsprosesser
i en klasse for seg selv, gjennomtenkte løsninger og oppfølging etter kjøpet.

Logoen (valgt forslag 48) er ordmerket PROSΛLE i Cinzel med vid sperring.
A-en har ingen tverrstrek og står som et fjell. Under navnet går en tynn
fjellrygg, og under den slagordet «A HIGHER STANDARD». Logoen er inspirert av
Zahlove-profilen, men er ikke en kopi.

Oppsettet bygger fortsatt på trekkene fra «Bolt»-designet: nesten svart blekk
(#04091A) mot en lys, kjølig flate (#F8F6FE), Geist som brødtekst og én aksent
som bærer interaksjonen. Aksenten er champagnegull fra forslag 39.
Det isblå merkebåndet er tatt bort.

## Colors

- **Ink (#04091A):** Mørke bånd, hero og bunntekst. Tekst på lyse flater.
- **Paper (#F8F6FE):** Lys grunnflate.
- **Gold (#D9B77A):** Eneste aksent. Primærknapper og aktive tilstander.
- **Gold deep (#8A6A2C):** Gull som tekst på lys flate.
- **Deep sea (#0F304A):** Illustrasjoner og tagger.
- **Steel (#5A6278):** Dempet tekst og metadata.

## Typography

- **Archivo** 800, bredde 112 %, tett sperring, for alle overskrifter. Dette er Bolt-uttrykket.
- **Cinzel** bare i ordmerket, med Optima, Candara eller Palatino som reserveskrift. Ordmerket settes i 500 med 0.36em sperring og Λ i stedet for A.
- **Geist** for brødtekst og etiketter. Slagordet settes i Geist 500, versaler, 0.32em sperring.
- **JetBrains Mono** med tabulære tall for maskindata.

## Layout

Innhold maks 1200px bredt med minst 16px sidemarg. Seksjoner veksler mellom
mørke og lyse bånd. Rutenett med `gap`. Aldri tre like kort på
rad: bruk to kolonner i sikksakk eller et skjevt rutenett der ett kort er større.
Alt stables til én kolonne på mobil.

## Elevation & Depth

Flatt. Dybde kommer fra fargebånd og 1px linjer. Kun kortet i hero får en svak
gylden glød.

## Shapes

Store radier (20px) på kort, pilleform på knapper og tagger. Fjellryggen er en
tynn, skarp linje.

## Components

- **Knapp, primær:** gull på blekk eller papir, pilleform.
- **Knapp, sekundær:** blekk med lys tekst, eller omriss på mørk flate.
- **Logo:** en skarp, symmetrisk fjellsilhuett i Lofotveggen-stil, like bred som navnet og høyest i midten, står over ordmerket, og slagordet står under. Merke, navn og slagord har samme farge som teksten. Samme oppsett brukes i menyen, i hero og nederst på siden.
- **Knapper:** minst 48px høye (44px i header og faner), hover bare på enheter med mus.
- **Maskinkort:** modellnavn, tagger og en dataplate i mono. Pris vises som «Pris på forespørsel».
- **Partnerkort:** for bank og forsikring, med plassholder for partnernavn.

## Do's and Don'ts

- Gjør: bruk gull sparsomt, én tydelig handling per flate.
- Gjør: skriv på norsk bokmål. Slagordet «A HIGHER STANDARD» står på engelsk.
- Ikke: sett en A med tverrstrek i ordmerket.
- Ikke: bruk Inter, Georgia eller Times New Roman.
- Ikke: kopier Bolts eller Zahloves logoer, navn eller bilder.
- Ikke: finn på priser, telefonnumre eller adresser.
