"""What the rendered page must and must not contain."""
import pytest

from portfolio.build import BuildRefused, build
from portfolio.content import build_site
from portfolio.models import Visibility


@pytest.fixture(scope='module')
def page(tmp_path_factory):
    out = tmp_path_factory.mktemp('dist')
    result = build(out)
    return result.page.read_text(encoding='utf-8')


def test_every_project_reaches_the_page(page):
    for project in build_site().projects:
        assert project.title in page


def test_no_private_or_employer_repository_is_linked(page):
    site = build_site()
    for project in site.projects:
        if project.visibility is Visibility.PUBLIC:
            continue
        # The repository name may appear as a title; a GitHub URL for it may not.
        assert f'github.com/S-Moha-M-Kashani/{project.slug}' not in page


def test_the_public_repositories_are_linked(page):
    assert 'github.com/S-Moha-M-Kashani/lodestar' in page
    assert 'github.com/S-Moha-M-Kashani/prompt-workbench' in page


def test_the_excerpts_are_inlined_with_their_source_location(page):
    for excerpt in build_site().excerpts:
        assert excerpt.title in page
        assert excerpt.path in page
        assert excerpt.code.splitlines()[0][:40] in page


def test_every_metric_brings_its_caveat(page):
    for project in build_site().projects:
        for metric in project.metrics:
            assert metric.caveat[:40] in page


def test_the_build_refuses_a_site_that_fails_the_gate(tmp_path):
    from dataclasses import replace

    site = build_site()
    private = next(p for p in site.projects if p.visibility is Visibility.PRIVATE)
    broken = replace(site, projects=tuple(
        replace(p, url='https://example.com') if p is private else p
        for p in site.projects))
    with pytest.raises(BuildRefused):
        build(tmp_path / 'out', site=broken)
    assert not (tmp_path / 'out' / 'index.html').exists()


def test_the_static_files_land_next_to_the_page(tmp_path):
    result = build(tmp_path / 'out')
    root = result.page.parent
    for name in ('css/style.css', 'css/code.css', 'js/app.js', 'assets/favicon.svg'):
        assert (root / name).is_file(), name
