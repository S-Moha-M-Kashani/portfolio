"""Syncing an excerpt out of a repository: the happy path, and the two ways it
is meant to fail — a moved anchor and a secret in the slice."""
import json
from dataclasses import replace

from portfolio.content.demos import EXCERPTS
from portfolio.demos import slice_of, sync_one
from portfolio.models import Excerpt, Visibility

SOURCE = '\n'.join([
    'import os',                      # 1
    '',                               # 2
    'def verdict(rows):',             # 3
    '    """A tie when the lead is inside the error."""',   # 4
    '    return "tie"',               # 5
])


def _repo(tmp_path, body=SOURCE, name='raglab'):
    path = tmp_path / name / 'src' / 'thing.py'
    path.parent.mkdir(parents=True)
    path.write_text(body, encoding='utf-8')
    return tmp_path


def _excerpt(**overrides) -> Excerpt:
    base = dict(slug='demo', project='raglab', title='Demo',
                path='src/thing.py', language='python', why='because',
                lines=(3, 5), anchor='def verdict(', visibility=Visibility.PRIVATE)
    return Excerpt(**{**base, **overrides})


def test_slice_is_inclusive_and_dedented():
    assert slice_of(SOURCE, (3, 5)).splitlines()[0] == 'def verdict(rows):'
    assert slice_of('    a = 1\n    b = 2\n', (1, 2)) == 'a = 1\nb = 2'


def test_a_good_excerpt_lands_in_the_cache(tmp_path):
    cache = tmp_path / 'cache'
    result = sync_one(_excerpt(), _repo(tmp_path), cache)
    assert result.ok, result.detail
    payload = json.loads((cache / 'demo.json').read_text())
    assert payload['code'].startswith('def verdict(')
    assert payload['lines'] == [3, 5]


def test_a_moved_anchor_fails_loudly(tmp_path):
    cache = tmp_path / 'cache'
    result = sync_one(_excerpt(anchor='def screen('), _repo(tmp_path), cache)
    assert not result.ok
    assert 'anchor' in result.detail
    assert not cache.exists()


def test_a_secret_in_the_slice_stops_the_sync(tmp_path):
    body = SOURCE.replace('import os', 'TOKEN = "ghp_abcdefghijklmnopqrst"')
    result = sync_one(_excerpt(lines=(1, 5)), _repo(tmp_path, body), tmp_path / 'cache')
    assert not result.ok
    assert 'redaction' in result.detail


def test_a_missing_file_is_reported_not_raised(tmp_path):
    result = sync_one(_excerpt(path='nope.py'), _repo(tmp_path), tmp_path / 'cache')
    assert not result.ok and 'not found' in result.detail


def test_every_shipped_excerpt_names_an_anchor():
    # Without one, a refactor in the source repository silently re-points the
    # excerpt at whatever now occupies those lines.
    assert all(replace(excerpt, code='').anchor for excerpt in EXCERPTS)
