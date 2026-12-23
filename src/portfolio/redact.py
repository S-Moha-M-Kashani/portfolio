"""The scan every excerpt has to pass before it can reach the page.

The portfolio publishes code out of private repositories, which is exactly the
situation in which a key, an internal hostname or a customer name escapes. So
nothing is copied without being scanned first, and a finding stops the sync
rather than warning about it.

Two of these patterns are not theoretical: the code audits found a private
package index host and an API key committed in other repositories on this
machine. That is the reason this module exists.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

#: The one address that is allowed to appear anywhere public.
PUBLIC_EMAIL = 's.moha.m.kashani@gmail.com'

#: Words that mean a line came from the employer tree and must not be shown.
EMPLOYER_TERMS = ('allsafe', 'abas', 'jedox', 'allinfret')


@dataclass(frozen=True)
class Finding:
    rule: str
    line_no: int
    line: str

    def __str__(self) -> str:
        return f'  line {self.line_no}: {self.rule} — {self.line.strip()[:90]}'


RULES: tuple[tuple[str, re.Pattern[str]], ...] = (
    ('OpenAI-style API key', re.compile(r'\bsk-[A-Za-z0-9_-]{16,}')),
    ('OpenRouter key', re.compile(r'\bsk-or-v1-[A-Za-z0-9]{8,}')),
    ('GitHub token', re.compile(r'\bgh[pousr]_[A-Za-z0-9]{16,}')),
    ('AWS access key id', re.compile(r'\bAKIA[0-9A-Z]{12,}')),
    ('Anthropic key', re.compile(r'\bsk-ant-[A-Za-z0-9_-]{16,}')),
    ('assigned secret', re.compile(
        r'(?i)\b(password|passwd|secret|api[_-]?key|token)\b\s*[:=]\s*'
        r'["\'][^"\']{6,}["\']')),
    ('private IPv4 address', re.compile(
        r'\b(?:10|127)\.\d{1,3}\.\d{1,3}\.\d{1,3}\b'
        r'|\b192\.168\.\d{1,3}\.\d{1,3}\b'
        r'|\b172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3}\b')),
    ('internal host name', re.compile(r'(?i)\b\w*(devpi|intranet|\.local|\.intern)\w*\b')),
    ('private key block', re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----')),
    ('employer term', re.compile(r'(?i)\b(' + '|'.join(EMPLOYER_TERMS) + r')\b')),
)

_EMAIL = re.compile(r'\b[\w.+-]+@[\w-]+\.[\w.-]+\b')


def scan(text: str) -> list[Finding]:
    """Every line that trips a rule, with the rule that caught it.

    An empty list means the text is clear. Anything else means the sync stops:
    a redaction that is applied automatically is a redaction nobody reviews.
    """
    findings: list[Finding] = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        for rule, pattern in RULES:
            if pattern.search(line):
                findings.append(Finding(rule, line_no, line))
        for address in _EMAIL.findall(line):
            if address.lower() != PUBLIC_EMAIL:
                findings.append(Finding('unexpected email address', line_no, line))
    return findings


def is_clear(text: str) -> bool:
    return not scan(text)


def report(findings: list[Finding]) -> str:
    if not findings:
        return 'clear'
    return '\n'.join(str(finding) for finding in findings)
