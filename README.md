# webpage

A minimal static site with four sections: math notes, music, book reviews and a serialised novel (Project 1).

## Adding things

Everything you write lives in `content/`. File names are sorted, so start them
with a number (`02-...`, `03-...`) to set the order. The number is dropped from
the page's URL.

| Section | Put this in | Notes |
| --- | --- | --- |
| Math notes | `content/notes/NN-name.tex` | Uses `\title{}` and `\date{}`. An optional first line `% badge: Algebraic Geometry` sets the tag on the card. Theorem environments and `\newcommand` macros are supported. A `.md` file also works. |
| Music | `content/music/NN-name.mp3` | Any of mp3, ogg, m4a, wav, flac, opus. Set the display title and tag in `content/site.json` under `"music"`; without that, the title comes from the file name and the tag shows the track length. |
| Reviews | `content/reviews/NN-name.md` | Markdown with a header: `title`, `author`, and optional `badge`. |
| Novel (Project 1) | `content/novel/NN-chapter-name.md` | Markdown with a header: `title`, and optional `badge` (for example `Volume 1`). The page heading becomes "Chapter N: title". The section name and description are in `content/site.json` under `"novel"`. |

The home page text, your interests and the section descriptions are in
`content/site.json`.

## Building

You need [pandoc](https://pandoc.org/installing.html) and Python 3.

```sh
python3 build.py
```

This writes the finished site to `site/`. Open `site/index.html` in a browser
to check it. Each LaTeX note is first converted to Markdown in
`content/notes/markdown/` (you can read or edit that copy), then to HTML.
Equations are rendered in the browser with KaTeX.

## Publishing on GitHub Pages

The workflow in `.github/workflows/pages.yml` runs `build.py` and publishes
`site/` on every push to `main`. Turn it on once: repository **Settings → Pages
→ Build and deployment → Source: GitHub Actions**.

The `site/` folder is plain HTML, so it can also be uploaded to any static host
(Cloudflare Pages, Netlify) as is.
