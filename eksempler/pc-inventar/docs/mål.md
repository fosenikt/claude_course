# Mål

## Hva skal løses
Vi vet for lite om tilstanden på klientene våre: hvor gamle Defender-signaturene er, hvilke
maskiner som ikke har fått oppdateringer, hvilke sertifikater som utløper, hvor det er tomt
på disk. Informasjonen finnes på hver maskin, men samles ikke inn.

## For hvem
Fosen IKT. Dette er et internt verktøy, ikke noe kommuneansatte skal bruke.

## Hvorfor et vindu og ikke et skript
Målet er todelt:

1. **Praktisk:** en teknisk person skal kunne kjøre den på en maskin og se svaret med én gang.
2. **Demonstrere:** vise i kurs at en AI-agent kan lage en *desktop-applikasjon*, ikke bare et
   konsollskript. Det endrer hva folk tror er mulig, og det gjør at ikke-tekniske kolleger
   også kan kjøre den.

## Avgrensning
- **Proof of concept.** Samler inn fra *én* maskin, den den kjører på.
- **Ingen sentral innsamling.** «Send til server» finnes som knapp, men er avskrudd, og
  mottakssiden er bevisst ikke en del av dette prosjektet.
- **Ingen administratorrettigheter.** Det som krever admin hoppes over.
- **Ingenting som må installeres.** Kun PowerShell og WinForms.

## Ferdig når
Én kommando åpner et vindu som viser åtte områder med innsamlede data, tydelig markerer hva
som ble hoppet over, og kan eksportere til JSON og til en selvstendig HTML-rapport.

## Neste steg (ikke i dette prosjektet)
Innsamling fra alle klienter til ett sted. Det er en tjeneste som skal kjøre i vårt eget
docker-miljø – se `nettside/videre/produksjon.md`.
