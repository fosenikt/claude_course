# Beslutninger

## PowerShell med WinForms
**Hvorfor:** det er den korteste veien til et vindu på Windows. Ingenting å installere, ingen
byggekjede, ingen kjøretid som må rulles ut. Finnes på hver klient vi har. Alternativene
(Python med Tkinter, C# med WPF, Electron) krever alle noe som ikke er der fra før.

## Hver innsamling isoleres i `Hent`
Alle åtte områder kjøres gjennom en funksjon som fanger feil, legger dem i `$HoppetOver` og
returnerer `$null`.

**Hvorfor:** skriptet skal kjøre på maskiner vi ikke har sett. Mangler Defender-modulen, eller
krever et felt rettigheter brukeren ikke har, skal *det ene området* falle ut – ikke hele
rapporten. Uten dette får man et verktøy som stopper på første maskin som er litt annerledes.

Konsekvensen: brukeren må få vite hva som mangler. Derfor står «hoppet over» i rødt nederst i
vinduet og i rapporten – ikke skjult i en loggfil.

## «Send til server» er avskrudd som standard
Knappen aktiveres bare med `-Endepunkt <url>`, og spør om bekreftelse før noe sendes.

**Hvorfor:** det er grensa mellom prototype og drift. Alt før knappen kan en teknisk person
gjøre selv; en tjeneste som tar imot inventar fra alle klienter skal driftes ordentlig. At
knappen *finnes* viser retningen; at den er *av* viser at retningen går gjennom Fosen IKT.

## UTF-8 med BOM
`src/inventar.ps1` lagres med BOM.

**Hvorfor:** Windows PowerShell 5.1 antar ANSI for `.ps1`-filer uten BOM, og norske tegn blir
til søppel i vinduet. Med BOM leser både 5.1 og 7 fila riktig. Dette er lett å ødelegge ved
redigering – derfor står det både i `README.md` og i toppkommentaren i fila.

## Registeret, ikke `Win32_Product`, for programvare
**Hvorfor:** `Win32_Product` trigger en MSI-rekonfigurering på hver maskin den spørres på, og
er tregt. Uninstall-nøklene i registeret gir samme informasjon uten bivirkninger.
