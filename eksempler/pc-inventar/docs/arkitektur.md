# Arkitektur

```
pc-inventar/
└── src/
    └── inventar.ps1     # alt: innsamling, rapport og vindu i én fil
```

Én fil er et bevisst valg – den skal kunne kopieres til en maskin og kjøres.

## Tre deler i fila
| Del | Innhold |
|-----|---------|
| Innsamling | `Hent`, `Get-Inventar` – åtte områder, hvert isolert |
| Rapport | `Ut-Html` – bygger en selvstendig HTML-streng |
| Vindu | WinForms-oppsett, `Vis-Inventar` og knappehandlerne |

Skillet er reelt: de to første delene har ingen avhengighet til vinduet. Det er derfor de kan
testes uten å åpne noe GUI, ved å kjøre alt før `# ----- vindu`.

## Datastruktur
`Get-Inventar` returnerer:

```
Maskinnavn, Bruker, Samlet (tidsstempel)
Data       -> ordered hashtable: områdenavn -> ordered hashtable av felt/verdi
HoppetOver -> liste med tekst: "<område> - <feilmelding>"
```

`[ordered]@{}` overalt, så rekkefølgen i vinduet, i JSON-en og i HTML-rapporten er den samme
og forutsigbar.

## Kilder per område
| Område | Kilde |
|--------|-------|
| Maskin | `Win32_ComputerSystem`, `Win32_BIOS` |
| Operativsystem | `Win32_OperatingSystem` |
| Oppdateringer | `Get-HotFix` |
| Disker | `Win32_LogicalDisk` (DriveType 3) |
| Nettverk | `Get-NetIPConfiguration` |
| Defender | `Get-MpComputerStatus` |
| Sertifikater | `Cert:\LocalMachine\My` |
| Programvare | Uninstall-nøkler i registeret |

## Utgående nettverk
Ingen – med mindre `-Endepunkt` er satt. Da POSTes JSON dit, én gang, etter bekreftelse i en
dialog. Ingen retry, ingen kø, ingen mellomlagring: dette er en prototype.

## Hva som skjer hvis det slutter å virke
Ingenting avhenger av den. Den kjøres manuelt av en person som ser resultatet med én gang.
Feiler et enkeltområde, står det i vinduet. Feiler hele skriptet, er det en parse-feil som
vises i konsollet.
