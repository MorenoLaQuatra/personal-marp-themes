# Linux Day Enna theme

Standalone MARP theme `linuxday-enna`, derived from Moreno La Quatra's academic conference theme for a visual public talk.

## Register in VS Code

Add this URL to the existing `markdown.marp.themes` array in VS Code user settings. Preserve any other themes already registered.

```json
{
  "markdown.marp.themes": [
    "https://raw.githubusercontent.com/MorenoLaQuatra/personal-marp-themes/refs/heads/main/linuxday-enna.css"
  ]
}
```

Use the theme name, not its URL, in the Markdown frontmatter:

```yaml
marp: true
size: 16:9
theme: linuxday-enna
paginate: true
```

The six Fira Sans/Fira Mono webfont faces are embedded in the CSS. The remote theme does not depend on another local repository, relative font paths or Google Fonts requests. Font licenses and copyright notices are included in `licenses/fira/`.

## Self-contained background and event assets

The default Plexus background is embedded as a PNG data URI in this CSS, alongside the six font faces. No separate image or JavaScript file is required for the theme, PDF export or editor preview. The generated image uses `opacity: 0.1`, `linkDistance: 0.55`, `backgroundOpacity: 0.5`, `gradientAngle: 140` and the supplied generator's other defaults, frozen at t=0.

Animation is an optional HTML-export enhancement, not something a CSS file can execute. The Linux Day deck inlines its animation library, settings and lifecycle script into its standalone HTML; it needs no CDN or external script. The static embedded background remains the fallback for reduced motion and print.

Event logos are not included in the public theme. A deck can set a different local background when needed:

```yaml
style: |
  section {
    background-image: url('assets/background.png');
  }
header: '<span>Speaker · Event</span>'
footer: '<img src="assets/linuxenna-logo.png" alt="LinuxEnna">'
```

Keep these assets beside the slide source. The main slide content is vertically centered within the content area; split and column layouts keep their natural height so they do not consume the centering space. The speaker/event header, logo footer, sources and pagination remain fixed. The theme puts the speaker/event line in a small header at the upper left and keeps only the logo at the lower left. It reserves separate space for sources and uses large descriptive titles. To force a white slide, apply `<!-- _class: white -->`.

## Local exports

A downloaded, identical copy of this CSS can be passed to MARP CLI with `--theme linuxday-enna.css`. This lets exports work without fetching the remote theme. The authoring preview may use the URL while the CLI uses that snapshot.

## Components

- `cover`: left-aligned title slide.
- `split`, `split wide-art`, `columns`: restrained text/figure and comparison layouts.
- `diagram`, `diagram short`, `diagram tall`: diagrams with controlled heights.
- `sources`: short source links above the footer.
- `image-slot`: intentional placeholders, never broken image paths.
- `asset-frame`: replacement photo/screenshot with preserved aspect ratio.
- `request`, `callout`, `paper`: concrete requests, a key consequence, or a document example.
- `harnesses`: table layout with unbroken product names in the first column.

Keep one teaching move per slide, with enough explanation to understand it without the speaker repairing missing meaning. Avoid walls of text, decorative card grids, badges and one-sided accent borders.

## Checks

```sh
python3 -m unittest discover -s tests -v
```

`tests/test_linuxday_enna.py` checks registration, embedded webfonts, lack of deck-specific dependencies and bundled font licenses. Browser layout and readability still need checking on the actual slides.
