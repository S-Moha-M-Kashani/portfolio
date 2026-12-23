"""Rules about the content itself, rather than about the page it becomes."""
from portfolio.content import build_site
from portfolio.content.demos import REPOS
from portfolio.models import Visibility

SITE = build_site()


def test_project_slugs_are_unique():
    slugs = [project.slug for project in SITE.projects]
    assert len(slugs) == len(set(slugs))


def test_every_excerpt_belongs_to_a_known_private_or_public_project():
    slugs = {project.slug: project for project in SITE.projects}
    for excerpt in SITE.excerpts:
        assert excerpt.project in slugs
        assert slugs[excerpt.project].visibility is not Visibility.EMPLOYER


def test_every_excerpt_has_a_synced_body():
    missing = [excerpt.slug for excerpt in SITE.excerpts if not excerpt.code]
    assert not missing, f'run `portfolio demos`: {missing}'


def test_every_repository_referenced_by_an_excerpt_is_registered():
    for excerpt in SITE.excerpts:
        assert excerpt.project in REPOS


def test_employer_projects_describe_but_never_link():
    for project in SITE.projects:
        if project.visibility is Visibility.EMPLOYER:
            assert project.url is None
            assert project.note


def test_the_chapters_used_by_projects_all_exist():
    chapter_ids = {chapter_id for chapter_id, _, _ in SITE.chapters}
    assert {project.chapter for project in SITE.projects} <= chapter_ids
