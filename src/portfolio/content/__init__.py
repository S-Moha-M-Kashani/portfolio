"""Assembles everything into one `Site` object.

The excerpt bodies are not stored in the manifest — they are read out of the
cache under `excerpts/`, which `portfolio demos` fills from the local
repositories. A missing cache is not an error: the site still builds, the code
chapter simply says the excerpt has not been synced.
"""
from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path

from ..models import Excerpt, Site
from .demos import EXCERPTS
from .education import DEGREES, HONORS
from .references import REFERENCES
from .profile import PROFILE
from .projects import ALSO, PROJECTS
from .skills import PUBLICATIONS, SKILLS
from .timeline import MILESTONES

CACHE_DIR = Path(__file__).parent / 'excerpts'

CHAPTERS: tuple[tuple[str, str, str], ...] = (
    ('person', 'Who I am', 'The person before the stack'),
    ('journey', 'Career', 'What I changed, result first'),
    ('education', 'Education', 'Studies and distinctions'),
    ('lab', 'The lab', 'Problems I spotted, what I built, what it achieved'),
    ('production', 'In production', 'What ran at allsafe for four years'),
    ('code', 'Code', 'Private repositories, read over my shoulder'),
    ('craft', 'Craft', 'Skills, papers, and where my edges are'),
    ('references', 'References', 'What the people I worked for wrote'),
    ('contact', 'Epilogue', 'Say hello'),
)


def load_excerpts(cache_dir: Path = CACHE_DIR) -> tuple[Excerpt, ...]:
    """The manifest, with each body filled in from the cache when it is there."""
    filled = []
    for excerpt in EXCERPTS:
        cached = cache_dir / f'{excerpt.slug}.json'
        code = ''
        if cached.is_file():
            payload = json.loads(cached.read_text(encoding='utf-8'))
            code = payload.get('code', '')
        filled.append(replace(excerpt, code=code))
    return tuple(filled)


def build_site(cache_dir: Path = CACHE_DIR) -> Site:
    return Site(
        profile=PROFILE,
        chapters=CHAPTERS,
        milestones=MILESTONES,
        projects=PROJECTS,
        skills=SKILLS,
        publications=PUBLICATIONS,
        excerpts=load_excerpts(cache_dir),
        also=ALSO,
        degrees=DEGREES,
        honors=HONORS,
        references=REFERENCES,
    )


__all__ = ['CHAPTERS', 'build_site', 'load_excerpts']
