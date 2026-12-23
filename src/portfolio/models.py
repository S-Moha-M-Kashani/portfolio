"""The shapes the site is built from.

Every page element on the site is one of these objects, so a claim can only
reach the page by being written down here first — with its evidence, its
visibility and, where one exists, the repository it can be checked against.

`Visibility` is the reason this module exists at all. A public project may
carry a link; a private one may not, and an employer project may not even
carry code. `portfolio.check` enforces that rule rather than trusting the
author to remember it.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Visibility(str, Enum):
    """Who may see the source behind a project.

    PUBLIC    — a repository anyone can open; a link is required.
    PRIVATE   — Moha's own code, not published; excerpts only, never a link.
    EMPLOYER  — written at allsafe; employer IP. Described, never quoted.
    """

    PUBLIC = 'public'
    PRIVATE = 'private'
    EMPLOYER = 'employer'


@dataclass(frozen=True)
class Link:
    label: str
    url: str
    icon: str = 'link'


@dataclass(frozen=True)
class Stat:
    """A number in the hero band. `note` says what the number is counting, so
    a visitor never has to guess what a bare figure means."""

    label: str
    value: str
    note: str = ''


@dataclass(frozen=True)
class Profile:
    name: str
    credential: str
    headline: str
    roles: tuple[str, ...]          # cycled by the typewriter
    intro: tuple[str, ...]          # paragraphs, plain prose
    traits: tuple[tuple[str, str], ...]   # (title, sentence)
    location: str
    availability: str
    languages: str
    email: str
    timezone: str
    links: tuple[Link, ...]
    stats: tuple[Stat, ...] = ()


@dataclass(frozen=True)
class Milestone:
    """One row of the journey. `kind` colours the marker: work, research,
    study or teaching."""

    period: str
    title: str
    place: str
    body: str
    kind: str = 'work'
    tags: tuple[str, ...] = ()
    wins: tuple[tuple[str, str], ...] = ()   # (result label, how) — result first


@dataclass(frozen=True)
class Metric:
    """A claim and what backs it. `caveat` is not optional decoration: a
    number whose limits are not written down is not reported here."""

    claim: str
    outcome: str
    caveat: str = ''


@dataclass(frozen=True)
class Project:
    slug: str
    title: str
    kicker: str                     # one line, shown on the card
    summary: str
    chapter: str                    # 'lab' | 'production' | 'teaching'
    visibility: Visibility
    tags: tuple[str, ...] = ()
    stack: tuple[str, ...] = ()
    body: tuple[str, ...] = ()      # paragraphs, shown in the detail panel
    highlights: tuple[str, ...] = ()
    metrics: tuple[Metric, ...] = ()
    url: str | None = None          # only ever set for PUBLIC
    period: str = ''
    scale: str = ''                 # "641 commits · 1,300 tests", free text
    excerpts: tuple[str, ...] = ()  # slugs into the excerpt library
    note: str = ''                  # the honest qualifier, always shown
    problem: str = ''               # the problem I spotted
    built: str = ''                 # what I built about it
    result: str = ''                # what it achieved — the "so what"

    @property
    def is_linkable(self) -> bool:
        return self.visibility is Visibility.PUBLIC and bool(self.url)


@dataclass(frozen=True)
class SkillGroup:
    title: str
    items: tuple[str, ...]
    note: str = ''


@dataclass(frozen=True)
class Excerpt:
    """A few lines of real code, copied out of a repository at sync time.

    `path` and `lines` are kept so the excerpt can be traced back to the file
    it came from; `why` says what a reader is meant to notice. `code` is
    filled by `portfolio.demos` and is empty in the manifest itself.
    """

    slug: str
    project: str                    # project slug
    title: str
    path: str
    language: str
    why: str
    lines: tuple[int, int] = (0, 0)
    anchor: str = ''               # must appear in the slice, or the sync fails
    code: str = ''
    visibility: Visibility = Visibility.PRIVATE

    @property
    def location(self) -> str:
        start, end = self.lines
        return f'{self.path}:{start}-{end}' if end else self.path


@dataclass(frozen=True)
class Reference:
    """A letter or recommendation, cited in the text as `[ref:N]`.

    Letters are never published: the page quotes them and says the full letter
    is available on request. A LinkedIn recommendation is public already, so
    it carries `url`.
    """

    num: int
    who: str
    role: str
    kind: str                        # 'Recommendation letter', 'Employment reference', ...
    date: str
    quote: str                       # the line shown on hover
    quotes: tuple[str, ...] = ()     # everything quoted in the list at the bottom
    url: str | None = None           # only for references that are public already
    note: str = ''                   # e.g. "German original, translated"

    @property
    def on_request(self) -> bool:
        return self.url is None


@dataclass(frozen=True)
class Degree:
    period: str
    title: str
    place: str
    grade: str                       # the distinction, shown as a badge
    body: str
    distinctions: tuple[str, ...] = ()
    links: tuple[Link, ...] = ()


@dataclass(frozen=True)
class Honor:
    year: str
    text: str


@dataclass(frozen=True)
class Publication:
    title: str
    venue: str
    year: str
    url: str | None = None
    note: str = ''


@dataclass(frozen=True)
class Site:
    """Everything the templates are given, assembled once in `content`."""

    profile: Profile
    chapters: tuple[tuple[str, str, str], ...]   # (id, label, heading)
    milestones: tuple[Milestone, ...]
    projects: tuple[Project, ...]
    skills: tuple[SkillGroup, ...]
    publications: tuple[Publication, ...]
    excerpts: tuple[Excerpt, ...] = field(default_factory=tuple)
    also: str = ''                  # the smaller projects, in one sentence
    degrees: tuple[Degree, ...] = ()
    honors: tuple[Honor, ...] = ()
    references: tuple[Reference, ...] = ()

    def by_chapter(self, chapter: str) -> tuple[Project, ...]:
        return tuple(p for p in self.projects if p.chapter == chapter)

    def excerpts_for(self, slug: str) -> tuple[Excerpt, ...]:
        return tuple(e for e in self.excerpts if e.project == slug)

    def tags_in(self, chapter: str) -> tuple[str, ...]:
        seen: list[str] = []
        for project in self.by_chapter(chapter):
            for tag in project.tags:
                if tag not in seen:
                    seen.append(tag)
        return tuple(seen)
