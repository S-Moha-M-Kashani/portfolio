"""An optional, cached look at the public side of GitHub.

The reference site this one is modelled on reads everything live in the
browser. Here the fetch happens in Python at build time instead, for two
reasons: most of Moha's repositories are private, so a live call would mostly
return 404s, and a page that depends on an unauthenticated API works right up
until the hourly limit runs out in front of a recruiter.

So `portfolio fetch` writes `data/github.json`, the build folds it in if it is
there, and the site is complete without it.
"""
from __future__ import annotations

import json
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

API = 'https://api.github.com'
USER = 'S-Moha-M-Kashani'
TIMEOUT = 10

#: The repositories the site links to. Anything else stays out of the fetch.
PUBLIC_REPOS = ('lodestar', 'prompt-workbench', 'forecast-evaluation-field-guide')


def _get(url: str, token: str | None = None) -> dict:
    request = urllib.request.Request(url, headers={
        'Accept': 'application/vnd.github+json',
        'User-Agent': 'moha-portfolio-build',
        **({'Authorization': f'Bearer {token}'} if token else {}),
    })
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        return json.loads(response.read().decode('utf-8'))


def fetch(user: str = USER, repos: tuple[str, ...] = PUBLIC_REPOS,
          token: str | None = None) -> dict:
    """Profile and per-repository facts, or as much of them as the API gives.

    Never raises for a network problem: a failed call becomes an `errors` entry
    and the rest of the payload is returned, because a build must not depend on
    someone else's uptime.
    """
    payload: dict = {'user': user,
                     'fetched': datetime.now(timezone.utc).isoformat(timespec='seconds'),
                     'profile': {}, 'repos': {}, 'errors': []}
    try:
        profile = _get(f'{API}/users/{user}', token)
        payload['profile'] = {
            'avatar': profile.get('avatar_url'),
            'public_repos': profile.get('public_repos'),
            'followers': profile.get('followers'),
            'name': profile.get('name'),
        }
    except (urllib.error.URLError, OSError, ValueError) as error:
        payload['errors'].append(f'profile: {error}')

    for repo in repos:
        try:
            data = _get(f'{API}/repos/{user}/{repo}', token)
            payload['repos'][repo] = {
                'stars': data.get('stargazers_count'),
                'forks': data.get('forks_count'),
                'language': data.get('language'),
                'pushed': (data.get('pushed_at') or '')[:10],
                'description': data.get('description'),
            }
        except (urllib.error.URLError, OSError, ValueError) as error:
            payload['errors'].append(f'{repo}: {error}')
    return payload


def write(path: Path, payload: dict) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + '\n', encoding='utf-8')
    return path


def read(path: Path) -> dict:
    """The cached payload, or an empty one when there is no cache."""
    if not path.is_file():
        return {'profile': {}, 'repos': {}, 'errors': ['no cache'], 'fetched': ''}
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except ValueError:
        return {'profile': {}, 'repos': {}, 'errors': ['unreadable cache'], 'fetched': ''}
