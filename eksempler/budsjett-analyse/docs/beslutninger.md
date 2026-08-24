# Beslutninger

## SVG i fila, ikke et graf-bibliotek
Grafene tegnes som SVG direkte i HTML-fila. Alternativet var Chart.js eller Plotly fra CDN.

**Hvorfor:** rapporten skal kunne åpnes offline, sendes som ett vedlegg, og virke på et lukket
nett. Et bibliotek hentet ved kjøring gir en fil som ser tom ut hos mottakeren. Prisen er at
grafene må tegnes for hånd, og at de er enkle.

## Oppdiktede eksempeldata i repoet
`data/budsjett-2026.xlsx` genereres av `src/lag_testdata.py` med fast `random.seed`.

**Hvorfor:** repoet er offentlig. Ekte kommunale budsjettall er ikke persondata, men de er
heller ikke våre å publisere. Fast seed gjør at demoen ser lik ut hver gang – viktig når fila
skal brukes foran en sal.

## Terskel på 5 % for hva som er et avvik
`TERSKEL_PROSENT = 5.0`.

**Hvorfor:** periodiseringen i økonomisystemet er sjelden helt jevn over året, så små avvik er
støy. 5 % skiller støy fra noe verdt å se på uten å bli så høy at reelle funn forsvinner.
Konstanten står øverst i fila, så den er lett å justere.

## Vurderingen er regelbasert, ikke fritekst
Avsnittet «hva peker seg ut» genereres av `vurdering()` fra faste regler.

**Hvorfor:** en leser skal kunne etterprøve hvert punkt mot tallene i tabellen over. Regelbasert
tekst kan ikke finne på noe. Den sier også eksplisitt at periodiseringen er ujevn, så rapporten
ikke leses som en dom.

## Ansvarsnavn som gruppering, ikke ansvarsnummer
Grafen per ansvar grupperer på navn.

**Hvorfor:** leseren kjenner «Helse og omsorg», ikke «3100».
