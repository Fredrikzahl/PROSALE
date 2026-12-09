---
version: alpha
name: PROSALE
description: >
  Bolt-inspirert designsystem for PROSALE (anleggsutstyr, maskinsalg, utleie,
  rådgivning, kjemi). Nesten svart blekk, lys fiolett-hvit flate og champagnegull
  som aksent, i et Apple-inspirert oppsett med store sentrerte overskrifter og
  myke fliser. Ordmerket i Cinzel er inspirert av Zahlove-profilen.
colors:
  primary: "#040616"
  ink: "#040616"
  ink-raised: "#0E1230"
  paper: "#F8F6FE"
  paper-raised: "#FFFFFF"
  gold: "#D6BD85"
  gold-deep: "#E2CC96"
  deep-sea: "#0F304A"
  steel: "#5A6278"
  line: "#E3E0EE"
  on-ink: "#FFFFFF"
  on-ink-muted: "#A6A6AD"
  on-gold: "#040616"
typography:
  display:
    fontFamily: Geist
    fontSize: 4rem
    fontWeight: 800
    lineHeight: 1.02
    letterSpacing: -0.035em
  h2:
    fontFamily: Geist
    fontSize: 2.75rem
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: -0.028em
  h3:
    fontFamily: Geist
    fontSize: 1.3125rem
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: -0.02em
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
  lg: 10px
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
    backgroundColor: "{colors.ink-raised}"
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
og finansiering og forsikring gjennom samarbeidspartnere.

Uttrykket er inspirert av strømmetjenester: alltid mørk flate, et bilde i full
bredde øverst med budskapet nede til venstre, og maskiner i rader med kort som
rulles sidelengs. Fargene kommer fra logopakken: mørkeblå #040616 som flate,
navy #040540 og gull med gradient fra #ECDCB2 til #C4A468.

Logoen er filene fra PROSALE-logopakken (forslag 95/96): PROSALE med A-en som
fjelltopp, en fjellkjede under og «A HIGHER STANDARD». Nettsiden bruker
assets/logo/: gull i toppbildet, hvit i menyen og bunnen, og A-ikonet som favicon.
Logoen tegnes aldri om i kode.

## Colors

- **Mørkeblå (#040616):** Grunnflaten på hele siden.
- **Hevet flate (#0E1230):** Kort og fliser.
- **Gull (#D6BD85):** «Be om tilbud», merker på kort og nummer i trinn.
- **Gulltekst (#E2CC96):** Gull tekst på mørk flate.
- **Hvit knapp:** Hovedhandlingen i toppbildet, som i strømmetjenester.

## Typography

- **Geist** 800 med tett sperring for overskrifter, og 400 for brødtekst.

## Layout

Innholdet går i full bredde med 4 vw sidemarg. Maskiner vises i rader som rulles
sidelengs på mobil. Trinnene i «Slik jobber vi» har store konturtall. Alt stables
til én kolonne på mobil.

## Elevation & Depth

Flatt. Kort løftes og skaleres litt ved hover på enheter med mus.

## Shapes

Små radier (6 til 10px) på knapper og kort.

## Components

- **Logo:** SVG-filene fra logopakken, aldri tegnet om.
- **Knapper:** minst 48px høye (44px i menyen), hover bare på enheter med mus.
- **Maskinkort:** bilde, modellnavn, nøkkeltall og en handling. Pris vises som «Pris på forespørsel».
- **Partnerrad:** partnernavn som brikker til logofilene finnes.

## Do's and Don'ts

- Gjør: skriv på norsk bokmål. Slagordet «A HIGHER STANDARD» står på engelsk.
- Ikke: kopier logoer, navn eller bilder fra Netflix, Bolt, Zahlove eller partnerne.
- Ikke: finn på priser, telefonnumre eller adresser.
