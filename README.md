# portfolio

A one-page portfolio for **Moha Kashani** — built as a small Python project
rather than a folder of hand-written HTML, because the content is the
interesting part and it deserves a type and a test.

Inspired by [Tsukinome.github.io](https://github.com/Tsukinome/Tsukinome.github.io):
the same idea of a portfolio told as chapters with a command palette, a theme
toggle and a code viewer. The difference is where the work happens. That site
fetches everything live in the browser; this one renders in Python at build
time, because most of the repositories behind it are **private** and a page
that depends on an unauthenticated GitHub API is a page that breaks at the
worst moment.

```bash
uv sync                   # or: pip install -e .
portfolio demos           # copy code excerpts out of the local repositories
portfolio fetch           # optional: cache the public GitHub numbers
portfolio build           # writes dist/
portfolio serve           # http://127.0.0.1:8000, rebuilds on reload
```

## What it produces

`dist/index.html` plus a stylesheet, a script and one generated syntax
stylesheet — no runtime dependencies, no build step in the browser, and the
whole thing opens from a `file://` URL. Nine chapters, written the way a
big-tech CV is: result first, then how.

| Chapter | What is in it |
| --- | --- |
| Prologue | Name, roles, live local time, four stats, availability |
| Who I am | The person, with each claim backed by a numbered reference |
| Career | Karakoo, DHBW, Turing College, Intellimenta, allsafe, Haeger, research, with result-first wins |
| Education | Ph.D. (Magna Cum Laude), M.Sc., B.Sc., certificate, and the honours list |
| The lab | Thirteen own projects, each as Problem → Built → Result |
| In production | Twelve systems from allsafe, described without any source code |
| Code | Real excerpts from the private repositories, with the file and line range they came from |
| Craft | Skills, publications, talks, and a group titled "Where my edges are" |
| References | Eight recommendations and the students’ feedback, quoted word for word; letters are available on request |

Citations such as `[ref:1,3]` in the content render as `[ref. 1, 3]`; hovering
one shows who said it and whether the full letter is available on request or
public on LinkedIn.

## How it is put together

```
src/portfolio/
├── models.py          the shapes: Project, Milestone, Excerpt, Metric, Visibility
├── content/           the site's actual content, as Python
│   ├── profile.py     who he is
│   ├── timeline.py    the journey
│   ├── projects.py    every project, with its evidence and its caveats
│   ├── skills.py      skills and publications
│   ├── education.py   degrees, distinctions and honours
│   ├── references.py  the numbered recommendations
│   ├── demos.py       which files may be quoted, and from where
│   └── excerpts/      the synced excerpt cache (committed)
├── check.py           the honesty gate — build refuses when it complains
├── demos.py           copies excerpts out of the local repos, scan first
├── redact.py          the scan: keys, internal hosts, addresses, employer terms
├── highlight.py       Pygments, at build time, for both themes
├── github.py          optional cached fetch of the public repo numbers
├── build.py           Jinja2 render + static copy
├── serve.py           development server
└── templates/, static/
```

### Adding a project

Append a `Project` to `PROJECTS` in `content/projects.py` and rebuild. The tags
you give it become the filter buttons; a `Metric` without a `caveat` fails the
check on purpose.

### The honesty gate

`portfolio check` runs before every build and refuses to write the site when:

- a **public** project has no link, or a **private** or **employer** project has one;
- a project that is not public is missing the note that says so;
- an excerpt names an unknown project, quotes employer code, or is not synced;
- a cached excerpt trips the redaction scan;
- a metric is stated without its caveat;
- any text on the page matches a forbidden pattern — the unsubstantiated
  turnover figure, a claim of Swiss residence, a role email address, or a
  repository name that has been mixed up before.

Those rules come from the canonical-facts file in the private application
knowledge base. The point is that they are executable: a claim that fails is a
build that does not happen.

### Excerpts from private repositories

`portfolio demos` reads the files listed in `content/demos.py` out of
`~/Projects/<repo>`, checks that each slice still contains the anchor string it
was chosen for (so a moved function fails loudly instead of quoting the wrong
lines), runs the redaction scan, and writes the result into
`content/excerpts/`. That cache is committed, which is what lets the site build
on a machine — a CI runner, for instance — that has none of the source
repositories.

**Nothing from the allsafe tree is ever quoted.** That code belongs to the
employer, so the production chapter describes the architecture and the method
and shows no source at all.

## Docker

```bash
docker compose up site     # the built page on http://localhost:8081
docker compose up dev      # the dev server on http://localhost:8082
```

`site` is a two-stage build: Python renders `dist/` during `docker build`, and
the image that comes out is nginx plus those files — no Python, no source. The
render runs the honesty gate, so a page that fails the gate is an image that
never finishes building.

`dev` is the same Python layer kept as-is, running `portfolio serve` with
`src/` and `data/` mounted from the host, so an edit to
`content/projects.py` shows up on the next reload.

Build one image by hand if you would rather not use compose:

```bash
docker build --target site -t portfolio-site .
docker run --rm -p 8081:80 portfolio-site
```

## Deploying

`.github/workflows/pages.yml` builds the site with Python and publishes
`dist/` to GitHub Pages on a push to `main`. The excerpt cache is committed, so
the runner needs nothing but this repository.

## Tests

```bash
uv run pytest
```

They cover the redaction scan, the excerpt sync (including the anchor check and
a refusal when a secret is present), the honesty gate, and that a built page
contains no link to a private repository.
