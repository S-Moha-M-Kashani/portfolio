"""The scan is the only thing standing between a private repository and the
open web, so it is tested from both directions: what it must catch, and what it
must not flag."""
from portfolio.redact import PUBLIC_EMAIL, is_clear, scan


def test_ordinary_code_is_clear():
    code = ('def verdict(found):\n'
            '    """No winner when the lead is inside the error."""\n'
            '    return "tie"\n')
    assert is_clear(code)


def test_an_api_key_is_caught():
    findings = scan('OPENAI_KEY = "sk-abcdefghijklmnopqrstuvwx"\n')
    assert findings
    assert any('key' in finding.rule for finding in findings)


def test_an_internal_address_is_caught():
    assert scan('DEVPI = "http://192.168.10.4:3141/root/dev"\n')


def test_a_foreign_email_is_caught_and_the_public_one_is_not():
    assert scan('contact: someone@example-customer.com\n')
    assert is_clear(f'contact: {PUBLIC_EMAIL}\n')


def test_an_employer_term_is_caught():
    findings = scan('# ported from the allsafe order engine\n')
    assert any(finding.rule == 'employer term' for finding in findings)


def test_a_finding_reports_its_line_number():
    findings = scan('fine = 1\nAKIA1234567890ABCD\n')
    assert findings[0].line_no == 2
