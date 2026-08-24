# Eksempel: Klient-inventar

En **desktop-applikasjon** – et ekte vindu, ikke et konsollskript – som samler inn hva en
Windows-maskin vet om seg selv, viser det i en tabell, og kan lagre det som JSON eller
HTML-rapport.

Prøvd live i kurs og virket. Det er et **proof of concept**: neste steg er innsamling fra
flere klienter til ett sted, og det er en oppgave for Fosen IKT.

## Hva den samler inn
Maskinvare og serienummer · OS-versjon og oppetid · siste KB-oppdatering · ledig plass per
disk · aktive nettverksgrensesnitt · Defender-status og signaturdato · sertifikater som
utløper innen 90 dager · installert programvare.

Alt **uten administratorrettigheter** og uten noe som må installeres.

## Kjør den
Ligger i `eksempler/pc-inventar/`:

```
powershell -ExecutionPolicy Bypass -File src\inventar.ps1
```

Vinduet åpner og begynner å samle inn med én gang.

## Poenget
- **En AI-agent kan lage et vindu, ikke bare et skript.** Det endrer hva folk tror er mulig.
- **PowerShell med WinForms er den korteste veien til en desktop-app på Windows** – ingenting
  å installere, ingen byggekjede, finnes på hver klient.
- **Robusthet er noe du ber om.** «Hopp over det som krever admin, og vis tydelig hva som ble
  hoppet over» er én setning i prompten, og forskjellen på en demo og et verktøy. Mangler
  Defender-modulen, hopper appen over *det ene området* – ikke hele rapporten.
- **Grensa mellom prototype og drift går ved «send til server».**

## «Send til server» er avskrudd
Knappen finnes, men er av som standard. En tjeneste som skal ta imot inventar fra alle
klientene våre hører ikke på klienten – den skal kjøre i vårt eget docker-miljø, med adresse,
sertifikat og backup. Se [Fra prototype til drift](../videre/produksjon.md).

Det er nettopp derfor eksempelet stopper der det stopper: alt før den knappen kan du gjøre
selv, alt etter den er vårt.
