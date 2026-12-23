"""Render the site.

One page comes out: `dist/index.html`, with the stylesheet, the script and the
assets beside it. The content objects are passed straight into the template, so
adding a project is an edit to `content/projects.py` and nothing else.

The build refuses to write anything while `portfolio.check` has a complaint.
That is the point of having the check.
"""
from __future__ import annotations

import json
import re
import shutil
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from jinja2 import Environment, PackageLoader, select_autoescape
from markupsafe import Markup, escape

from . import github
from .check import check
from .highlight import render as highlight_code
from .highlight import stylesheet
from .content import build_site
from .content.references import BY_NUMBER
from .models import Site, Visibility

STATIC = Path(__file__).parent / 'static'
DEFAULT_OUT = Path('dist')
GITHUB_CACHE = Path('data') / 'github.json'


class BuildRefused(RuntimeError):
    """The honesty gate said no."""


@dataclass
class BuildResult:
    page: Path
    bytes_written: int
    projects: int
    excerpts: int
    github_fetched: str

    def __str__(self) -> str:
        return (f'{self.page} — {self.bytes_written:,} bytes, '
                f'{self.projects} projects, {self.excerpts} excerpts'
                + (f', GitHub data from {self.github_fetched}'
                   if self.github_fetched else ', no GitHub data'))


def environment() -> Environment:
    env = Environment(
        loader=PackageLoader('portfolio', 'templates'),
        autoescape=select_autoescape(['html', 'xml']),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    env.filters['tagid'] = lambda value: value.lower().replace(' ', '-')
    env.filters['rich'] = rich
    env.filters['highlight'] = lambda excerpt: Markup(
        highlight_code(excerpt.code, excerpt.language))
    return env


def _cite(match: re.Match) -> str:
    """`[ref:1,3]` → a citation whose numbers open a hover card (app.js) and,
    without JavaScript, jump to the reference list at the bottom."""
    nums = [n.strip() for n in match.group(1).split(',') if n.strip()]
    links = ', '.join(
        f'<a class="ref" href="#ref-{n}" data-ref="{n}" '
        f'aria-label="Reference {n}: {escape(BY_NUMBER[int(n)].who)}">{n}</a>'
        for n in nums)
    return f'<span class="cite">[ref.&nbsp;{links}]</span>'


def rich(text: str) -> Markup:
    """Prose, with `backticked` words turned into code spans, `[ref:N]` into
    hover citations and bare https links into links.

    The text is escaped first and only then marked up, so the content files can
    hold ordinary characters — an ampersand, a less-than — without anyone having
    to think about HTML while writing about a project.
    """
    html = str(escape(text))
    html = re.sub(r'`([^`]+)`', r'<code>\1</code>', html)
    html = re.sub(r'(?<!["=])(https://[^\s<,]+[^\s<,.])',
                  r'<a href="\1" target="_blank" rel="noopener">\1</a>', html)
    html = re.sub(r'\s*\[ref:([\d,\s]+)\]', lambda m: '&nbsp;' + _cite(m), html)
    return Markup(html)


def reference_payload(site: Site) -> str:
    """The hover cards' data, inlined like the excerpts."""
    return json.dumps({
        reference.num: {
            'who': reference.who,
            'role': reference.role,
            'kind': reference.kind,
            'date': reference.date,
            'quote': reference.quote,
            'note': reference.note,
            'url': reference.url,
        }
        for reference in site.references
    }, ensure_ascii=False).replace('<', r'\u003c')


def excerpt_payload(site: Site) -> str:
    """The code viewer's data, inlined so the page also works from a file://
    URL — a portfolio that needs a server to open is one more thing to explain."""
    return json.dumps([
        {
            'slug': excerpt.slug,
            'project': excerpt.project,
            'title': excerpt.title,
            'path': excerpt.path,
            'location': excerpt.location,
            'language': excerpt.language,
            'why': excerpt.why,
            'code': excerpt.code,
            'html': highlight_code(excerpt.code, excerpt.language),
            'visibility': excerpt.visibility.value,
        }
        for excerpt in site.excerpts
    ], ensure_ascii=False).replace('<', r'\u003c')


def copy_static(out_dir: Path) -> None:
    for item in STATIC.iterdir():
        target = out_dir / item.name
        if item.is_dir():
            shutil.copytree(item, target, dirs_exist_ok=True)
        else:
            shutil.copy2(item, target)


def build(out_dir: Path = DEFAULT_OUT, *, site: Site | None = None,
          strict: bool = True, github_cache: Path = GITHUB_CACHE) -> BuildResult:
    site = site or build_site()
    problems = check(site)
    if problems and strict:
        raise BuildRefused('the site was not written:\n'
                           + '\n'.join(str(problem) for problem in problems))

    gh = github.read(github_cache)
    page = environment().get_template('index.html.j2').render(
        site=site,
        profile=site.profile,
        github=gh,
        github_repos=gh.get('repos', {}),
        excerpt_json=excerpt_payload(site),
        reference_json=reference_payload(site),
        built=date.today().isoformat(),
        public=Visibility.PUBLIC,
        private=Visibility.PRIVATE,
        employer=Visibility.EMPLOYER,
        problems=problems,
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    copy_static(out_dir)
    (out_dir / 'css').mkdir(parents=True, exist_ok=True)
    (out_dir / 'css' / 'code.css').write_text(stylesheet(), encoding='utf-8')
    target = out_dir / 'index.html'
    written = target.write_text(page, encoding='utf-8')
    return BuildResult(target, written, len(site.projects), len(site.excerpts),
                       gh.get('fetched', ''))
