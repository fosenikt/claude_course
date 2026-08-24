# Hent startmalen

Startmalen gir Claude retningslinjene våre, så den jobber på «Fosen-måten».

## Hent den

Åpne mappen der prosjektet skal ligge, og skriv til Claude:

```
Last ned startmalen fra https://github.com/fosenikt/claude_course og pakk ut innholdet i startmal-mappa her.
```

!!! warning "Start Claude Code på nytt etterpå"
    Kommandoer som `/start` leses inn når økta begynner. Henter du malen midt i en økt, finnes
    ikke `/start` ennå – lukk og åpne Claude Code-panelet, eller åpne mappa på nytt.

    Virker `/start` likevel ikke: skriv **«start en ny oppgave»** med vanlige ord i stedet.
    Samme resultat.

## Én mappe per prosjekt

Startmalen hører til **ett** prosjekt. Skal du løse noe nytt, lag en ny mappe og hent malen
på nytt der – ikke legg den nye oppgaven som en undermappe i den gamle.

```
C:\claude\
├── leieavtaler-2026\     ← ett prosjekt, egen startmal
└── vernerunde\           ← et annet
```

Da vet Claude alltid hvilken `docs/`-mappe som gjelder, og hele mappa kan sendes videre til
Fosen IKT som den er.

## Start en oppgave

```
/start
```

Claude intervjuer deg på norsk – ett spørsmål av gangen – og setter i gang.
Finnes ikke kommandoen, skriv **«start en ny oppgave»** i stedet.

## Sjekk oppdateringer

Når du starter på noe nytt:

```
Sjekk om startmalen har en nyere versjon.
```

!!! warning "Før persondata: les [GDPR](../trygg-bruk/gdpr.md)."

## Skal løsningen leve videre?

Alt du bygger her kjører på din egen maskin. Skal flere bruke det, eller skal det kobles mot
egne systemer, se [Fra prototype til drift](../videre/produksjon.md) – kortversjonen er at du
pusher til GitHub og Fosen IKT tar over. **Ikke skaff egen server, hosting eller domene.**
