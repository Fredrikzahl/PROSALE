---
version: alpha
name: PROSALE
description: >
  Bolt-inspirert designsystem for PROSALE (anleggsutstyr, maskinsalg, utleie,
  rådgivning, kjemi). Nesten svart blekk, lys fiolett-hvit flate og champagnegull
  som aksent, i et Apple-inspirert oppsett med store sentrerte overskrifter og
  myke fliser. Ordmerket i Cinzel er inspirert av Zahlove-profilen.
colors:
  primary: "#0E0E10"
  ink: "#0E0E10"
  ink-raised: "#18181B"
  paper: "#F8F6FE"
  paper-raised: "#FFFFFF"
  gold: "#FF6A1A"
  gold-deep: "#FF8A4C"
  deep-sea: "#0F304A"
  steel: "#5A6278"
  line: "#E3E0EE"
  on-ink: "#FFFFFF"
  on-ink-muted: "#A6A6AD"
  on-gold: "#0E0E10"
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

Uttrykket er inspirert av strømmetjenester: alltid mørk flate (#0E0E10), et
bilde i full bredde øverst med budskapet nede til venstre, og maskiner vist i
rader med kort som rulles sidelengs. Aksenten er signaloransje (#FF6A1A), som
på anleggsmaskiner. Fargenøklene heter fortsatt gold og gold-deep i tokenlisten,
men verdiene er oransje.

Logoen er ordmerket PROSΛLE i Cinzel med vid sperring. Under navnet går
topplinjen av en tagget, symmetrisk fjellvegg i Lofotveggen-stil, i oransje.
Linjen er flat ut mot sidene og har bratte tinder samlet i midten. Under den
står slagordet «A HIGHER STANDARD» i hvitt.

## Colors

- **Ink (#0E0E10):** Grunnflaten på hele siden.
- **Ink raised (#18181B):** Kort og fliser.
- **Accent (#FF6A1A):** Fjellinjen, «Be om tilbud», merker på kort og nummer i trinn.
- **Accent text (#FF8A4C):** Oransje tekst på mørk flate.
- **Hvit knapp:** Hovedhandlingen i toppbildet, som i strømmetjenester.

## Typography

- **Geist** 800 med tett sperring for overskrifter, og 400 for brødtekst.
- **Cinzel** bare i ordmerket, 500, 0.36em sperring og Λ i stedet for A.

## Layout

Innholdet går i full bredde med 4 vw sidemarg. Maskiner vises i rader som rulles
sidelengs på mobil. Trinnene i «Slik jobber vi» har store konturtall. Alt stables
til én kolonne på mobil.

## Elevation & Depth

Flatt. Kort løftes og skaleres litt ved hover på enheter med mus.

## Shapes

Små radier (6 til 10px) på knapper og kort.

## Components

- **Logo:** ordmerke med oransje fjellinje under og hvitt slagord.
- **Knapper:** minst 48px høye (44px i menyen), hover bare på enheter med mus.
- **Maskinkort:** bilde, modellnavn, nøkkeltall og en handling. Pris vises som «Pris på forespørsel».
- **Partnerrad:** partnernavn som brikker til logofilene finnes.

## Do's and Don'ts

- Gjør: skriv på norsk bokmål. Slagordet «A HIGHER STANDARD» står på engelsk.
- Ikke: sett en A med tverrstrek i ordmerket.
- Ikke: kopier logoer, navn eller bilder fra Netflix, Bolt, Zahlove eller partnerne.
- Ikke: finn på priser, telefonnumre eller adresser.
