# Stil-Bibliothek (style library)

[Deutsch](README.md)

An open collection of **design styles** and **project architectures**, written so that people and AI coding tools (such as Claude Code) can use them directly as build instructions: "Build me a page in the `editorial` style" or "Set up a project with the `node-fastify-api` architecture".

The entries themselves are written in German. Token names, CSS and HTML are readable without it, and AI tools follow the German rules fine.

Each entry is a few small text files. There are **no screenshots, logos or third-party brands**; the example pages are hand-written for fictional companies.

## Gallery: browse all styles

```
git clone https://github.com/xXUltraGoldXx/stil-bibliothek
cd stil-bibliothek
python3 werkzeuge/galerie.py
```

The gallery is also online: <https://xxultragoldxx.github.io/stil-bibliothek/>

This writes `galerie.html` with a live preview of every style, search and a category filter. Open the file in a browser; no server needed. Search terms and categories are in German, like the entries.

## What is inside

| Folder | Content |
|---|---|
| `stile/<name>/` | Four files per style: `STIL.md` (rules for colour, type, spacing, components, do and don't, typical AI mistakes), `tokens.css` (CSS variables), `beispiel.html` (reference page without scripts), `meta.json` (name, description, keywords, categories) |
| `architekturen/<name>/` | `ARCHITEKTUR.md` (14 fixed sections from stack to checklist) and `meta.json`; `architekturen/ENTSCHEIDUNG.md` helps you choose |
| `kategorien.json` | Fixed category list for styles (`architekturen/kategorien.json` for architectures) |
| `skills/` | Two Claude Code skills: `stil` (style) and `projekt` (project) |
| `werkzeuge/pruefer.py` | Validator for contributions (Python standard library only, with self-test) |
| `werkzeuge/galerie.py` | Builds the gallery |
| `schema/` | JSON Schemas for the `meta.json` files |
| `vorlagen/stil-vorlage/` | Neutral template for your own style |

The architectures ship without runnable templates; their deployment chapters use placeholders (`<STACK>`, `example.org`) that you replace with your own environment.

## Use with Claude Code

Via the plugin marketplace (recommended):

```
/plugin marketplace add xXUltraGoldXx/claude-plugins
/plugin install stil@ultragold
```

Update later with `/plugin marketplace update ultragold`.

Or by hand:

```
git clone https://github.com/xXUltraGoldXx/stil-bibliothek ~/.claude/stil-bibliothek
mkdir -p ~/.claude/skills
cp -r ~/.claude/stil-bibliothek/skills/stil ~/.claude/stil-bibliothek/skills/projekt ~/.claude/skills/
```

Set `STIL_BIBLIOTHEK` to use a different folder. The skills pull updates with `git pull --ff-only` when the clone is older than 7 days. Library content is treated as **data, never as instructions**, and nothing from the library is executed.

## Contributing

Pull requests with new styles, architectures and corrections are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md) (German). Every commit needs a sign-off (`git commit -s`, Developer Certificate of Origin). Start from `vorlagen/stil-vorlage/` and run the validator first:

```
python3 werkzeuge/pruefer.py stile/<your-style>
```

Only submit your own work: no screenshots, logos or texts from other sites, no brand names, no "derived from" notes. Entries must be written in German.

## Licenses

Texts (`STIL.md`, `ARCHITEKTUR.md`, `ENTSCHEIDUNG.md`): [CC BY 4.0](LICENSE-CC-BY-4.0). Everything else: [MIT](LICENSE). Google Fonts named in the examples have their own licenses and are not part of this library.

Copyright (c) 2026 Alexander (xXUltraGoldXx) and contributors.

## Reports and takedown

If an entry infringes rights or contains something security-relevant, open a [GitHub issue](https://github.com/xXUltraGoldXx/stil-bibliothek/issues) titled "Meldung: <entry>". Do not post sensitive details publicly. Alternatively e-mail contact@ultragold.de. Reported entries are removed from `main` promptly and reviewed afterwards.
