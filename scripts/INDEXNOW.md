# IndexNow

Dopo un deployment riuscito, il job facoltativo `indexnow` estrae il tar di
GitHub Pages e confronta l’HTML minificato con l’ultimo artefatto
`indexnow-state`. Il confronto SHA-256 ignora le date dei file, i timestamp
della sitemap e l’anno automatico del copyright. Modifiche ai template o
ai riferimenti agli asset possono interessare più pagine.

Sono ammesse le pagine in sitemap con URL di directory sul dominio canonico,
canonical coincidente e senza refresh o noindex. Sono esclusi anche
`/privacy/` e `/servicetopics/`. Un vecchio URL viene segnalato come rimosso
quando manca il suo `index.html`. Se diventa un alias o resta online come
pagina esclusa, esce dal confronto senza notifica.

Senza stato precedente il job salva la fotografia iniziale senza invii.
La conservazione segue le impostazioni degli artefatti del repository.
Se scadono tutti, si riparte dalla fotografia iniziale e si perdono eventuali
invii pendenti. Un errore di recupero interrompe il job senza azzerare lo stato.

Il [protocollo IndexNow](https://www.indexnow.org/documentation) riceve
fino a 10.000 URL per POST su `https://api.indexnow.org/indexnow`.
HTTP 200 e 202 indicano ricezione (per 202 la verifica è in corso).
Gli altri esiti e i timeout lasciano gli URL in `pending` fino alla prossima
pubblicazione riuscita. Controllare i log del job e, per anticipare il
tentativo, avviare il workflow completo su master (ripubblica il sito).
Se il salvataggio dello stato fallisce dopo un invio, il confronto successivo
può ripetere la notifica.

La chiave è pubblica. Per ruotarla aggiornare `KEY` in `scripts/indexnow.py`
e sostituire il relativo `static/<chiave>.txt` con un file UTF-8 contenente
solo la nuova chiave. Non servono segreti aggiuntivi.

## Verifiche locali senza invio

```sh
python3 -B -m unittest discover -s scripts -p test_indexnow.py
python3 scripts/indexnow.py /percorso/build-produzione --previous /percorso/indexnow.json
```

Per simulare la prima esecuzione omettere `--previous`. Usare la base
`https://www.jacopodonati.it/` nella build. Riservare `--send` al workflow.
