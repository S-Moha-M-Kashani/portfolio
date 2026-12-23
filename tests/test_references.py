"""Citations: every [ref:N] resolves, letters stay private, quotes reach the page."""
import re

import pytest

from portfolio.build import build, rich
from portfolio.content import build_site
from portfolio.check import check

SITE = build_site()


@pytest.fixture(scope='module')
def page(tmp_path_factory):
    return build(tmp_path_factory.mktemp('dist')).page.read_text(encoding='utf-8')


def test_a_marker_becomes_a_citation_with_hover_links():
    html = str(rich('Built it alone [ref:2, 4].'))
    assert '[ref.&nbsp;' in html
    assert 'href="#ref-2"' in html and 'data-ref="4"' in html


def test_every_reference_is_listed_on_the_page(page):
    for reference in SITE.references:
        assert f'id="ref-{reference.num}"' in page
        assert reference.who in page


def test_letters_are_on_request_and_only_linkedin_links(page):
    letters = [r for r in SITE.references if r.on_request]
    assert len(letters) == 5
    assert page.count('Full letter available upon request') >= len(letters)
    assert '.pdf' not in page
    for reference in SITE.references:
        if reference.url:
            assert 'linkedin.com' in reference.url


def test_every_reference_is_cited_somewhere(page):
    cited = {int(n) for n in re.findall(r'data-ref="(\d+)"', page)}
    assert cited == {reference.num for reference in SITE.references}


def test_an_unknown_reference_fails_the_gate():
    from dataclasses import replace

    broken = replace(SITE, also=SITE.also + ' [ref:99]')
    assert any('unknown reference 99' in str(p) for p in check(broken))


def test_the_distinctions_reach_the_page(page):
    for grade in ('Magna Cum Laude', 'Very Good', 'top 5% of his batch', 'Top 1%'):
        assert grade in page
