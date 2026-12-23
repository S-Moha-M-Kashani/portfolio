"""Copying excerpts out of the private repositories, safely.

`sync()` reads each manifest entry from its repository, checks that the slice
still contains the anchor it was chosen for, runs the redaction scan over it,
and writes the result to the cache the build reads. Anything that fails is
reported and left out; nothing is redacted silently, because a redaction
nobody sees is a redaction nobody checked.

The cache is committed with the project, which is what lets the site build on a
machine that has none of the source repositories.
"""
from __future__ import annotations

import json
import textwrap
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from .content.demos import EXCERPTS, REPO_ROOT, REPOS
from .models import Excerpt
from .redact import report, scan


@dataclass
class SyncResult:
    slug: str
    ok: bool
    detail: str

    def __str__(self) -> str:
        mark = 'ok  ' if self.ok else 'FAIL'
        return f'{mark} {self.slug:<22} {self.detail}'


def slice_of(text: str, lines: tuple[int, int]) -> str:
    """The requested line range, 1-based and inclusive, with the common
    indentation removed so a nested block does not arrive wearing eight spaces."""
    start, end = lines
    rows = text.splitlines()
    if not start:
        return textwrap.dedent(text).strip('\n')
    chosen = rows[start - 1:end or len(rows)]
    return textwrap.dedent('\n'.join(chosen)).strip('\n')


def source_path(excerpt: Excerpt, repo_root: Path) -> Path:
    repo = REPOS.get(excerpt.project)
    if repo is None:
        raise KeyError(f'no repository registered for project {excerpt.project!r}')
    return repo_root / repo / excerpt.path


def sync_one(excerpt: Excerpt, repo_root: Path, cache_dir: Path) -> SyncResult:
    try:
        path = source_path(excerpt, repo_root)
    except KeyError as error:
        return SyncResult(excerpt.slug, False, str(error))
    if not path.is_file():
        return SyncResult(excerpt.slug, False, f'not found: {path}')

    code = slice_of(path.read_text(encoding='utf-8'), excerpt.lines)
    if excerpt.anchor and excerpt.anchor not in code:
        return SyncResult(
            excerpt.slug, False,
            f'anchor {excerpt.anchor!r} is not in {excerpt.location} any more — '
            'the file moved on; re-pick the line range')
    findings = scan(code)
    if findings:
        return SyncResult(excerpt.slug, False,
                          'redaction scan stopped it:\n' + report(findings))

    cache_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        'slug': excerpt.slug,
        'project': excerpt.project,
        'path': excerpt.path,
        'lines': list(excerpt.lines),
        'language': excerpt.language,
        'synced': date.today().isoformat(),
        'code': code,
    }
    (cache_dir / f'{excerpt.slug}.json').write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return SyncResult(excerpt.slug, True,
                      f'{len(code.splitlines())} lines from {excerpt.location}')


def sync(repo_root: Path = REPO_ROOT, cache_dir: Path | None = None,
         excerpts: tuple[Excerpt, ...] = EXCERPTS) -> list[SyncResult]:
    from .content import CACHE_DIR

    target = cache_dir or CACHE_DIR
    return [sync_one(excerpt, repo_root, target) for excerpt in excerpts]
