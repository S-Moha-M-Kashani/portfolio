"""Which files from the private repositories the site is allowed to show.

Every entry names a real file, a real line range and what a reader should
notice in it. `portfolio demos` reads them out of the local checkouts, runs
them past the redaction scan, and caches the result under `excerpts/` so the
site can be built on a machine that has none of those repositories — a build
server, for instance.

Nothing from the allsafe tree is listed here and nothing ever should be: that
code is employer IP. The production chapter describes; it does not quote.
"""
from __future__ import annotations

from pathlib import Path

from ..models import Excerpt, Visibility

#: Where the source repositories live when `portfolio demos` is run.
REPO_ROOT = Path.home() / 'Projects'

#: project slug -> directory name under REPO_ROOT
REPOS: dict[str, str] = {
    'raglab': 'raglab',
    'lodestar': 'lodestar',
    'nosrat-coach': 'nosrat_coach',
    'market-lens': 'market_lens',
    'course-studio': 'course_studio',
    'rag-approaches': 'rag_approaches',
}

EXCERPTS: tuple[Excerpt, ...] = (
    Excerpt(
        slug='raglab-verdict',
        project='raglab',
        title='The refusal rule',
        path='src/raglab/evaluation/leaderboard.py',
        language='python',
        lines=(234, 253),
        anchor='def verdict(',
        why='Twenty lines that decide whether raglab is allowed to name a winner. '
            'The two leading rows are compared against their combined standard '
            'error, and a lead smaller than that error is reported as a tie. One '
            'measured row cannot beat anything; equal question counts are not a '
            'shared sample. This is the whole ethic of the project in one function.',
        visibility=Visibility.PRIVATE,
    ),
    Excerpt(
        slug='raglab-judgescreen',
        project='raglab',
        title='Screening the judge before it judges',
        path='src/raglab/agents/extra_tools/judgescreen.py',
        language='python',
        lines=(1, 34),
        anchor='judge-shopping',
        why='If you pick the LLM judge after seeing the leaderboard it produces, '
            'you have picked the leaderboard. So screening is its own command with '
            'its own record, written to a separate directory — a screen is not a '
            'leaderboard row — and it runs on a held-out task whose answers are '
            'already known.',
        visibility=Visibility.PRIVATE,
    ),
    Excerpt(
        slug='raglab-judge-test',
        project='raglab',
        title='A test that states its own reasoning',
        path='src/raglab/agents/extra_tools/tests/test_judgescreen.py',
        language='python',
        lines=(1, 40),
        anchor='confident wrong',
        why='"A weak judge does not produce noisy rankings — it produces confident '
            'wrong ones." The screen pairs each verified answer with the same answer '
            'with one number changed, and the test asserts the pairing is balanced, '
            'because an unbalanced screen flatters a judge that always says yes.',
        visibility=Visibility.PRIVATE,
    ),
    Excerpt(
        slug='marketlens-guardrail',
        project='market-lens',
        title='No invented numbers',
        path='market_lens/llm/guardrail.py',
        language='python',
        lines=(1, 21),
        anchor='no-invented-numbers',
        why='The system prompt asks the model to use only the figures it was given. '
            'A prompt is a request, not a guarantee — so every numeric literal in '
            'the reply is re-derived and accounted for against a whitelist. The '
            'module also records which failure direction it had shipped unguarded, '
            'and why that is the one that matters.',
        visibility=Visibility.PRIVATE,
    ),
    Excerpt(
        slug='nosrat-isolation',
        project='nosrat-coach',
        title='What the HTTP surface must never hand back',
        path='tests/test_api_isolation.py',
        language='python',
        lines=(1, 12),
        anchor='somebody else',
        why='Two real accounts drive one running app against one database, and the '
            'test is written against the guarantee rather than against today’s '
            'wiring: a second account’s rows never appear in the first account’s '
            'responses. True now, and still the right thing to check after the next '
            'refactor.',
        visibility=Visibility.PRIVATE,
    ),
    Excerpt(
        slug='lodestar-adr',
        project='lodestar',
        title='A decision record, written before the code',
        path='docs/decisions/2026-07-29-agent-card-confirmation-gate-design.md',
        language='markdown',
        lines=(1, 14),
        anchor='confirmation gate',
        why='One of fourteen dated design records in lodestar. This is the one that '
            'took the assistant’s write path away: a card the agent invents becomes '
            'a proposal, and the board changes only when a person approves it.',
        visibility=Visibility.PUBLIC,
    ),
)
