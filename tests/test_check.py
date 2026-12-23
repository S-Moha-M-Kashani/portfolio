"""The honesty gate, tested against the real content and against the mistakes
it exists to catch."""
from dataclasses import replace

import pytest

from portfolio.check import check
from portfolio.content import build_site
from portfolio.models import Metric, Visibility


@pytest.fixture
def site():
    return build_site()


def test_the_real_site_passes(site):
    assert check(site) == [], '\n'.join(str(problem) for problem in check(site))


def _with_projects(site, projects):
    return replace(site, projects=tuple(projects))


def test_a_private_project_may_not_carry_a_link(site):
    private = next(p for p in site.projects if p.visibility is Visibility.PRIVATE)
    broken = _with_projects(site, [replace(private, url='https://example.com')
                                   if p is private else p for p in site.projects])
    assert any('must not carry a link' in problem.what for problem in check(broken))


def test_a_public_project_without_a_link_is_a_problem(site):
    public = next(p for p in site.projects if p.visibility is Visibility.PUBLIC)
    broken = _with_projects(site, [replace(public, url=None)
                                   if p is public else p for p in site.projects])
    assert any('no link' in problem.what for problem in check(broken))


def test_a_metric_without_a_caveat_is_a_problem(site):
    project = next(p for p in site.projects if p.metrics)
    naked = replace(project, metrics=(Metric('a claim', 'a number', ''),))
    broken = _with_projects(site, [naked if p is project else p for p in site.projects])
    assert any('caveat' in problem.what for problem in check(broken))


def test_a_forbidden_claim_is_caught(site):
    project = site.projects[0]
    overstated = replace(project, summary='Increased turnover by ~0.5M.')
    broken = _with_projects(site, [overstated if p is project else p
                                   for p in site.projects])
    assert any('turnover' in problem.what for problem in check(broken))


def test_an_unsynced_excerpt_is_caught(site):
    broken = replace(site, excerpts=tuple(replace(e, code='') for e in site.excerpts))
    assert all(any(problem.where == f'excerpt/{excerpt.slug}'
                   for problem in check(broken))
               for excerpt in site.excerpts)
