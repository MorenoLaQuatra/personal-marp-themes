# Community Talks

Tema MARP autonomo derivato da `academic-conferences.css`, senza modificarlo.
Mantiene tipografia, spaziatura generale, tabelle e componenti di conferenza.

## Uso

```yaml
marp: true
size: 16:9
theme: community-talks
paginate: true
header: 'Titolo del talk'
footer: 'Relatore'
```

Registrare il CSS locale in MARP o passarlo a `--theme community-talks.css`.
Il tema importa soltanto `default`, integrato in MARP. Non usa font remoti.

## Nuovi componenti

- `<div class="sources">` con righe vuote attorno al Markdown: riferimenti cliccabili a 16px, sopra il footer. Usare titoli brevi e di norma non più di tre fonti per slide.
- `<figure class="diagram">`: diagramma fino a 1100px, con altezza massima contenuta. Preferire SVG con testo descrittivo.
- `section.compact`: tabelle a 20px con celle meno alte. Non è una soluzione per slide sovraccariche.
- `.event-logo`: logo della copertina.
- `.license`: licenza della copertina.

## Layout per un racconto visuale

Applicare `<!-- _class: story -->` alle slide divulgative: corpo a 32px.

- `.big-line`: una frase a 58px, non un paragrafo da leggere.
- `.giant-word`: una sola sigla o parola grande.
- `.story-grid`: testo breve a sinistra e spazio immagine a destra.
- `.sidecopy`: testo grande nella colonna laterale.
- `.image-slot`: riquadro da 360px con descrizione dell'immagine da inserire.
- `.two-choices`: due alternative con etichette esplicite.
- `.project-row`: tre progetti, nome e un solo ruolo ciascuno.
- `.chat-line`: una richiesta concreta, con testo fittizio o chiaramente attribuito.
- `.paper`: un documento breve usato come esempio.

Mettere spiegazioni, eccezioni e battute facoltative nelle note. Alternare le
composizioni: non una tabella per ogni confronto e non una frase-slogan su ogni
slide. Le immagini mancanti possono essere lasciate come spazi intenzionali,
con un elenco separato di cosa inserire; non usare percorsi rotti come segnaposto.

## Accessibilità e stile

Bianco, blu e ambra come colori principali. Il colore non deve essere l'unico
indicatore di un significato: usare etichette, testo, frecce e confini espliciti.
Niente badge, bordi decorativi su un solo lato o citazioni tipografiche automatiche.
Il footer può contenere un logo locale, separato dalle fonti.

Il padding inferiore riserva spazio a fonti e footer. Non aggirarlo con font più
piccoli per il testo principale: ridurre il contenuto o separare la slide.

## Verifica

```bash
python3 -m unittest discover -s tests -v
npx --yes @marp-team/marp-cli@4.5.1 community-talks-demo.md \
  --no-config --html --theme community-talks.css \
  --pdf -o community-talks-demo.pdf
```

Il test controlla contratto CSS e contrasti minimi di testo per alcune coppie
principali, non certifica l'accessibilità di qualsiasi contenuto creato col tema.
