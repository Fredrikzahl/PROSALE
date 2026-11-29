---
version: alpha
name: PROSALE
description: >
  Bolt-inspirert designsystem for PROSALE (anleggsutstyr, maskinsalg, utleie,
  rådgivning, kjemi). Nesten svart blekk, lys fiolett-hvit flate, én limegrønn
  aksent. Polare navy- og isblå toner og vid sperring i etiketter er hentet som
  inspirasjon fra Zahlove-profilen.
colors:
  primary: "#04091A"
  ink: "#04091A"
  ink-raised: "#0C1428"
  paper: "#F8F6FE"
  paper-raised: "#FFFFFF"
  lime: "#C8F031"
  lime-deep: "#4A6B00"
  deep-sea: "#0F304A"
  ice: "#7FB3D9"
  steel: "#5A6278"
  line: "#E3E0EE"
  on-ink: "#F8F6FE"
  on-ink-muted: "#A3ABC2"
  on-lime: "#04091A"
typography:
  display:
    fontFamily: Archivo
    fontSize: 4.5rem
    fontWeight: 800
    lineHeight: 0.95
    letterSpacing: -0.03em
    fontVariation: "'wdth' 112"
  h2:
    fontFamily: Archivo
    fontSize: 2.75rem
    fontWeight: 800
    lineHeight: 1.0
    letterSpacing: -0.025em
    fontVariation: "'wdth' 108"
  h3:
    fontFamily: Archivo
    fontSize: 1.375rem
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: -0.01em
  wordmark:
    fontFamily: Archivo
    fontSize: 1.125rem
    fontWeight: 800
    letterSpacing: 0.32em
    fontVariation: "'wdth' 125"
  body-md:
    fontFamily: Inter
    fontSize: 1rem
    fontWeight: 400
    lineHeight: 1.6
  body-lg:
    fontFamily: Inter
    fontSize: 1.1875rem
    fontWeight: 400
    lineHeight: 1.55
  label-caps:
    fontFamily: Inter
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
    backgroundColor: "{colors.lime}"
    textColor: "{colors.on-lime}"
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
    textColor: "{colors.lime-deep}"
  divider:
    backgroundColor: "{colors.line}"
    height: 1px
  caption-dark:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-ink-muted}"
  contour-line:
    backgroundColor: "{colors.deep-sea}"
    textColor: "{colors.ice}"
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

Uttrykket bygger på trekkene fra «Bolt»-designet på getdesign.md: et nesten svart
blekk (#04091A) mot en lys, kjølig flate (#F8F6FE), tunge grotesk-overskrifter,
Inter som brødtekst og én limegrønn aksent som bærer all interaksjon. Vi låner
ikke Bolts merkevare, bare disse grunntrekkene.

Fra Zahlove-profilen tar vi med oss stemningen, ikke logoen: det polare
navy- og isblå spekteret, vidt sperrede versaletiketter og ideen om retning
oppover («A Higher Direction»). For PROSALE blir det til «Et høyere løft»,
og monogrammet er en fjelltopp som også leses som armen på en gravemaskin.

## Colors

- **Ink (#04091A):** Hovedflate for mørke bånd, hero og bunntekst. All tekst på lyse flater.
- **Paper (#F8F6FE):** Lys grunnflate. Kjølig, med et svakt fiolett skjær.
- **Lime (#C8F031):** Eneste aksent. Primærknapper, aktiv tilstand, små markører. Aldri som brødtekstfarge på lys flate.
- **Lime deep (#4A6B00):** Lime-familien når den må leses som tekst på lys flate.
- **Deep sea (#0F304A) og Ice (#7FB3D9):** Sekundære toner fra polarpaletten. Brukes i illustrasjoner, konturlinjer og tagger.
- **Steel (#5A6278):** Dempet tekst og metadata. Grått med blått skjær, aldri nøytral grå.

## Typography

- **Archivo** (variabel bredde) for overskrifter: 800 i vekt, litt utvidet bredde, tett sperring.
- **Ordmerket** settes i Archivo 800 på full bredde med 0.32em sperring, som et ekko av Zahloves vide versaler.
- **Inter** for brødtekst og etiketter. Etiketter er versaler med 0.22em sperring.
- **JetBrains Mono** med tabulære tall for maskindata (årsmodell, driftstimer, vekt).

## Layout

Innhold maks 1200px bredt med 16px minimum sidemarg. Seksjoner veksler mellom
mørke og lyse bånd. Rutenett med `gap`, ikke marger. Kort stables til én kolonne
under 720px.

## Elevation & Depth

Flatt. Dybde kommer fra fargebånd og 1px linjer, ikke skygger. Kun primærkortet
i hero får en svak lime glød.

## Shapes

Store radier (20px) på kort, pilleform på knapper og tagger. Monogrammet og
konturlinjene er de eneste skarpe vinklene, og de skal være skarpe.

## Components

- **Knapp, primær:** lime på blekk eller papir, pilleform.
- **Knapp, sekundær:** blekk med lys tekst, eller omriss på mørk flate.
- **Maskinkort:** modellnavn, tagger for kategori, og en dataplate i mono med år, timer og vekt. Pris vises som «Pris på forespørsel» til reelle priser finnes.
- **Partnerkort:** for bank og forsikring, med plassholder for partnernavn.

## Do's and Don'ts

- Gjør: bruk lime sparsomt, én tydelig handling per flate.
- Gjør: skriv på norsk bokmål, kort og konkret.
- Ikke: kopier Bolts eller Zahloves logoer, navn eller bilder.
- Ikke: finn på priser, telefonnumre eller adresser. Bruk tydelige plassholdere.
