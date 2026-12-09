# Sito Hugo — Jacopo Donati

## Struttura

- `hugo.toml`: configurazione, lingua, dominio canonico e menu.
- `content/`: pagine del sito in Markdown.
- `data/services.json`: voci dell’indice servizi.
- `data/books.json`: dati del portfolio.
- `data/clients.json`: esperienze editoriali mostrate nella homepage.
- `themes/goosen/`: tema autonomo, layout, CSS e partial Hugo.
- `static/`: file pubblici; include `robots.txt`.

## Requisiti

Hugo Extended 0.146 o successivo.

## Preview e build

```sh
hugo server
hugo --gc --minify
```

Il risultato statico viene scritto in `public/`.

## Contenuti

Nuovi servizi: aggiungere una voce in `data/services.json` e una pagina in `content/`, con `layout = "service"` nel front matter.

Il layout condiviso dei servizi supporta i campi facoltativi `pricing`, `pricingNote` (Markdown), `duration`, `cta` (`label` e `url`), `relatedServices` (percorsi di pagine servizio) e `serviceTopics`. I termini `serviceTopics` possono essere condivisi con gli articoli: il layout mostra automaticamente fino a quattro articoli pertinenti. I riferimenti non validi in `relatedServices` interrompono la compilazione.

Nuovi articoli evergreen: creare un file in `content/`, usare `layout = "article"` e mantenere un H1 unico nel layout. Articoli senza contenuto autorizzato non devono essere pubblicati.

Nuovo libro o contributo: aggiungere una voce in `data/books.json`. Copertina, descrizione e link esterno devono essere verificati prima dell’inserimento.

## Immagini

Copertine e ritratto autentici devono avere file locali in `assets/` o `static/`, testo alternativo esplicito e dimensioni esplicite quando inseriti nei layout. Non usare i segnaposto come contenuto finale.

## Font

Il CSS prevede Freight Text e Neue Haas Grotesk. Adobe Fonts va configurato solo con un kit web autorizzato fornito dal proprietario del sito. I nomi CSS presenti nel CSS sono nominali e richiedono verifica. Senza kit, restano attivi i fallback Georgia e Arial.

## Migrazione URL

La nuova configurazione usa `/editing/`, `/correzione-bozze/`, `/schede-di-lettura/`, `/ghostwriting/`, `/corsi/`, `/libri/`, `/chi-sono/` e `/contatti/`. Alias precedenti o reindirizzamenti permanenti lato hosting devono essere registrati solo dopo aver verificato gli URL del vecchio sito.
