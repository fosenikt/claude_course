# Mål

## Hva skal løses
En enhetsleder eller økonomirådgiver har en periodisert budsjettrapport i Excel og vil vite
**hvor de ligger an, og hva som stikker seg ut** – uten å lese 21 rader manuelt hver måned.

## For hvem
Enhetsledere, økonomi og kommunedirektørens stab. Ikke-teknisk publikum: resultatet må være
noe de kan sende videre til noen, ikke en tabell i et terminalvindu.

## Hvorfor
Avviksrapportering gjøres i dag ved å lese regnearket. Det som forsvinner er sammenhengen:
et lite prosentavvik på en stor post koster ofte mer enn et stort avvik på en liten post, og
underforbruk blir sjelden undersøkt i det hele tatt.

## Avgrensning
- **Engangs-analyse** (oppgavetype 1). Skal den kjøres jevnlig for flere enn én person, er det
  en annen oppgave – se `nettside/videre/produksjon.md`.
- Ingen kobling mot økonomisystemet. Inndata er en eksport brukeren legger i `data/`.
- Rapporten konkluderer ikke. Den peker på hva som er verdt å ta med til enheten.

## Ferdig når
Én kommando gir én selvstendig HTML-fil med nøkkeltall, de største overskridelsene, to grafer
og en liste over hva som peker seg ut – som kan åpnes offline og sendes på e-post.
