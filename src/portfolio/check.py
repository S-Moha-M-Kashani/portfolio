"""The gate the site has to pass before it is written.

Most of a portfolio's risk is not a broken link. It is a sentence that
overstates, a private repository that quietly acquires a URL, or a fact that
contradicts what is written on the CV. So the rules that matter are executable
here, and `portfolio build` runs them first and stops on a failure.

The forbidden phrases come from the canonical-facts file in the application
knowledge base; each one is a claim that was found to be unsupportable, or an
address that must never appear in public.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

from .content import build_site
from .models import Site, Visibility
from .redact import scan

#: (pattern, why it may not appear)
FORBIDDEN: tuple[tuple[str, str], ...] = (
    (r'0[.,]5\s*(M|Mio|million)', 'the turnover figure could not be substantiated — '
                                  'the segmentation claim stays qualitative'),
    (r'1\s*[-–]\s*3\s*%\s*(turnover|Umsatz)', 'same contested turnover metric'),
    (r'shinrainet', 'not Moha’s work; never claimed'),
    (r'olympiad[^.]{0,80}finalist|finalist[^.]{0,80}olympiad', 'passed the first Olympiad round only; never a finalist'),
    (r'(based|living|resident)\s+in\s+Switzerland', 'Baden is a postbox, not a residence'),
    (r'@intellimenta\.com', 'role address, never published'),
    (r'lehre\.dhbw-stuttgart\.de', 'teaching address, never published'),
    (r'prompt-engineering-showcase', 'that repository is the interview-practice app, '
                                     'not the prompt workbench'),
    (r'\bMercedes-Benz\b', 'not in the DHBW rosters; do not claim it'),
    (r'freshflow|sopra', 'a case study from a job application never names the company'),
    (r'retail-forecast-evaluation', 'the old study repository returns 404 since 2026-12-19'),
    (r'github\.com/S-Moha-M-Kashani/raglab', 'raglab is private'),
    (r'unsalaried', 'never said publicly'),
    (r'IT Consultant', 'Haeger was a training, not client work'),
)


@dataclass(frozen=True)
class Problem:
    where: str
    what: str

    def __str__(self) -> str:
        return f'  {self.where}: {self.what}'


def _text_of(site: Site) -> list[tuple[str, str]]:
    """Every piece of prose the site will show, labelled by where it lives."""
    chunks: list[tuple[str, str]] = []
    profile = site.profile
    chunks += [('profile', ' '.join(profile.intro)),
               ('profile', profile.headline),
               ('profile', profile.location),
               ('profile', ' '.join(f'{t} {b}' for t, b in profile.traits))]
    for milestone in site.milestones:
        chunks.append((f'milestone/{milestone.title}',
                       f'{milestone.title} {milestone.place} {milestone.body}'))
    for project in site.projects:
        body = ' '.join((project.kicker, project.summary, *project.body,
                         *project.highlights, project.note))
        body += ' '.join(f'{m.claim} {m.outcome} {m.caveat}' for m in project.metrics)
        chunks.append((f'project/{project.slug}', body))
    for group in site.skills:
        chunks.append((f'skills/{group.title}', ' '.join(group.items) + ' ' + group.note))
    for excerpt in site.excerpts:
        chunks.append((f'excerpt/{excerpt.slug}', excerpt.why))
    for milestone in site.milestones:
        chunks.append((f'milestone/{milestone.title}',
                       ' '.join(f'{a} {b}' for a, b in milestone.wins)))
    for project in site.projects:
        chunks.append((f'project/{project.slug}',
                       f'{project.problem} {project.built} {project.result}'))
    for degree in site.degrees:
        chunks.append((f'degree/{degree.title}',
                       ' '.join((degree.grade, degree.body, *degree.distinctions))))
    for reference in site.references:
        chunks.append((f'reference/{reference.num}',
                       ' '.join((reference.quote, *reference.quotes))))
    chunks.append(('also', site.also))
    return chunks


def check(site: Site | None = None) -> list[Problem]:
    site = site or build_site()
    problems: list[Problem] = []

    for project in site.projects:
        public = project.visibility is Visibility.PUBLIC
        if public and not project.url:
            problems.append(Problem(f'project/{project.slug}',
                                    'is public but carries no link'))
        if not public and project.url:
            problems.append(Problem(
                f'project/{project.slug}',
                f'is {project.visibility.value} and must not carry a link'))
        if not public and not project.note:
            problems.append(Problem(
                f'project/{project.slug}',
                'is not public, so it needs the note that says so'))

    known = {project.slug for project in site.projects}
    employer = {p.slug for p in site.projects if p.visibility is Visibility.EMPLOYER}
    for excerpt in site.excerpts:
        if excerpt.project not in known:
            problems.append(Problem(f'excerpt/{excerpt.slug}',
                                    f'names unknown project {excerpt.project!r}'))
        if excerpt.project in employer:
            problems.append(Problem(f'excerpt/{excerpt.slug}',
                                    'quotes employer code — never allowed'))
        if not excerpt.code:
            problems.append(Problem(f'excerpt/{excerpt.slug}',
                                    'has no cached body; run `portfolio demos`'))
        elif findings := scan(excerpt.code):
            problems.append(Problem(f'excerpt/{excerpt.slug}',
                                    f'{len(findings)} redaction findings in the cache'))

    for where, text in _text_of(site):
        for pattern, reason in FORBIDDEN:
            if re.search(pattern, text, flags=re.IGNORECASE):
                problems.append(Problem(where, f'{reason} (matched /{pattern}/)'))

    known_refs = {reference.num for reference in site.references}
    for where, text in _text_of(site):
        for group in re.findall(r'\[ref:([\d,\s]+)\]', text):
            for num in (int(n) for n in group.split(',') if n.strip()):
                if num not in known_refs:
                    problems.append(Problem(where, f'cites unknown reference {num}'))
    for reference in site.references:
        if reference.url and 'linkedin.com' not in reference.url:
            problems.append(Problem(f'reference/{reference.num}',
                                    'only LinkedIn recommendations carry a link; '
                                    'letters are available on request'))

    for project in site.projects:
        for metric in project.metrics:
            if not metric.caveat:
                problems.append(Problem(f'project/{project.slug}',
                                        f'metric “{metric.claim}” carries no caveat'))
    return problems
