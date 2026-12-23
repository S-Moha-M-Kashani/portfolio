"""The command line.

    portfolio build          render the site into dist/
    portfolio serve          build, then serve it and rebuild on each reload
    portfolio check          run the honesty gate and say what it found
    portfolio demos          re-copy the code excerpts from the local repos
    portfolio fetch          cache the public GitHub numbers into data/github.json

`build` runs `check` first and refuses to write when it fails, so the gate
cannot be skipped by forgetting it.
"""
from __future__ import annotations

import argparse
from pathlib import Path

from . import github
from .build import DEFAULT_OUT, GITHUB_CACHE, BuildRefused, build
from .check import check
from .content.demos import REPO_ROOT
from .demos import sync
from .serve import serve


def _build(args: argparse.Namespace) -> int:
    try:
        result = build(args.out, strict=not args.force)
    except BuildRefused as refusal:
        print(refusal)
        print('\nnothing was written. fix the findings, or pass --force to build anyway.')
        return 1
    print(result)
    return 0


def _serve(args: argparse.Namespace) -> int:
    serve(args.out, port=args.port, host=args.host)
    return 0


def _check(_args: argparse.Namespace) -> int:
    problems = check()
    if not problems:
        print('clear — every project, excerpt and number passed.')
        return 0
    print(f'{len(problems)} problem(s):')
    for problem in problems:
        print(problem)
    return 1


def _demos(args: argparse.Namespace) -> int:
    results = sync(repo_root=args.repos)
    for result in results:
        print(result)
    failed = [result for result in results if not result.ok]
    print(f'\n{len(results) - len(failed)} of {len(results)} excerpts synced.')
    return 1 if failed else 0


def _fetch(args: argparse.Namespace) -> int:
    payload = github.fetch(token=args.token)
    github.write(args.cache, payload)
    for error in payload.get('errors', []):
        print(f'  note: {error}')
    print(f'wrote {args.cache} — {len(payload.get("repos", {}))} repositories')
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog='portfolio', description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    subparsers = parser.add_subparsers(dest='command', required=True)

    build_parser = subparsers.add_parser('build', help='render the site into dist/')
    build_parser.add_argument('-o', '--out', type=Path, default=DEFAULT_OUT)
    build_parser.add_argument('--force', action='store_true',
                              help='write the site even when the honesty gate complains')
    build_parser.set_defaults(func=_build)

    serve_parser = subparsers.add_parser('serve', help='serve the site locally')
    serve_parser.add_argument('-o', '--out', type=Path, default=DEFAULT_OUT)
    serve_parser.add_argument('-p', '--port', type=int, default=8000)
    serve_parser.add_argument('--host', default='127.0.0.1')
    serve_parser.set_defaults(func=_serve)

    check_parser = subparsers.add_parser('check', help='run the honesty gate')
    check_parser.set_defaults(func=_check)

    demos_parser = subparsers.add_parser(
        'demos', help='copy the code excerpts out of the local repositories')
    demos_parser.add_argument('--repos', type=Path, default=REPO_ROOT,
                              help=f'where the repositories live (default: {REPO_ROOT})')
    demos_parser.set_defaults(func=_demos)

    fetch_parser = subparsers.add_parser('fetch', help='cache the public GitHub numbers')
    fetch_parser.add_argument('--cache', type=Path, default=GITHUB_CACHE)
    fetch_parser.add_argument('--token', default=None,
                              help='a GitHub token, only to raise the rate limit')
    fetch_parser.set_defaults(func=_fetch)

    args = parser.parse_args(argv)
    return args.func(args)
