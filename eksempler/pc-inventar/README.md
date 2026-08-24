# Eksempel: Klient-inventar

En **desktop-applikasjon** – et ekte vindu, ikke et konsollskript – som samler inn hva en
Windows-maskin vet om seg selv, viser det i en tabell, og kan lagre det som JSON eller
HTML-rapport.

Prøvd live i kurs og virket. Det er et **proof of concept**: neste steg er å samle inn fra
flere klienter til ett sted, og det er en oppgave for Fosen IKT.

## Slik kjører du den

```
powershell -ExecutionPolicy Bypass -File src\inventar.ps1
```

Vinduet åpner og begynner å samle inn med én gang. Det tar noen sekunder.

- **Krever ingen administratorrettigheter**
- **Krever ingenting installert** – bare PowerShell og WinForms, som finnes på hver klient
- Sender ingenting noe sted

## Hva den samler inn

| Område | Innhold |
|--------|---------|
| Maskin | Produsent, modell, serienummer, BIOS, prosessorer, RAM, domene |
| Operativsystem | Versjon og build, arkitektur, installasjonsdato, oppetid, ledig minne |
| Oppdateringer | Antall KB-er, siste KB, dato, dager siden |
| Disker | Ledig plass per disk, i GB og prosent |
| Nettverk | Aktive grensesnitt med IP og gateway |
| Defender | Sanntidsbeskyttelse, signaturversjon og -dato, dager gammel, sist skannet |
| Sertifikater | Antall i `LocalMachine\My` som utløper innen 90 dager, med datoer |
| Programvare | Antall installerte programmer, og de fem sist installerte |

## Den feiler ikke, den hopper over

Hver innsamling kjøres gjennom en `Hent`-funksjon som svelger feil. Mangler Defender-modulen,
eller krever et felt rettigheter du ikke har, blir **det ene området** hoppet over – ikke hele
rapporten. Det som ble hoppet over står nederst i vinduet i rødt, og i rapporten.

Det er verdt å be om eksplisitt når du bygger noe som skal kjøre på maskiner du ikke
kontrollerer. Ellers får du et skript som stopper på første maskin som er litt annerledes.

## «Send til server»

Knappen er **avskrudd med vilje**. Skal den brukes:

```
powershell -ExecutionPolicy Bypass -File src\inventar.ps1 -Endepunkt https://<adresse>/inventar
```

Da blir knappen aktiv, og den spør om bekreftelse før noe forlater PC-en. JSON-en POSTes til
endepunktet.

**Mottakssiden er ikke en oppgave for klienten.** En tjeneste som tar imot inventar fra alle
klientene våre skal kjøre i vårt eget docker-miljø, med adresse, sertifikat og backup –
se [Fra prototype til drift](../../nettside/videre/produksjon.md).

## Poenget i kurset

- **En AI-agent kan lage et vindu, ikke bare et skript.** Det endrer hva folk tror er mulig.
- **PowerShell + WinForms er den korteste veien til en desktop-app på Windows** – ingenting å
  installere, ingen byggekjede, kjører på hver klient vi har.
- **Robusthet er noe du ber om.** «Hopp over det som krever admin, og vis tydelig hva som ble
  hoppet over» er én setning i prompten, og forskjellen på en demo og et verktøy.
- **Grensa mellom prototype og drift går ved «send til server».** Alt før den knappen kan du
  gjøre selv. Alt etter den er vårt.

## Om fila

`src/inventar.ps1` er lagret som **UTF-8 med BOM**. Det må den være – uten BOM tolker Windows
PowerShell 5.1 norske tegn feil, og vinduet fylles med rare tegn. Husk det hvis du redigerer
fila i en editor som ikke bevarer BOM.

Prompten som laget den ligger i presentasjonsdekket:
`presentasjon/it-demoer.html`, demo **B**.
