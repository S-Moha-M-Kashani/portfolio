"""Who Moha is, in his own voice.

Facts follow `App docs/.claude/09-canonical-facts.md` (checked 2026-12-23):
residence Radolfzell, 10+ years research and 5+ years industry, available from
1 January 2027, three communities, and only the personal email address.
The structure follows the big-tech CV: the "so what" first, problems spotted
and owned, influence without a title.
"""
from __future__ import annotations

from ..models import Link, Profile, Stat

PROFILE = Profile(
    name='Moha Kashani',
    credential='Dr. rer. nat.',
    headline='Applied AI Engineer · RAG, evaluation & forecasting systems · Ph.D. physicist',
    roles=(
        'an applied AI engineer',
        'a solution engineer for AI and data',
        'a RAG and evaluation engineer',
        'a forecasting practitioner',
        'a university lecturer',
        'a physicist by training',
    ),
    intro=(
        'I take AI from a vague request to a system people use every day — and I '
        'prove it works before anyone has to trust it.',
        'Impact you can measure: as the only data scientist at a German manufacturer '
        'I took AI from requirements to production for five departments. One system '
        'cut daily production planning from 2 hours to 5 minutes; the platform I '
        'built alone ran in production for four years [ref:2], and sales leadership '
        'credited my customer analytics with a significant contribution to sales [ref:1].',
        'Influence without a title: with no team under me, I got purchasing, sales, '
        'production, quality and the CEO and CDO to adopt AI, acted as Product Owner '
        'for the data projects and founded the internal knowledge platform [ref:2]. '
        'Colleagues outside tech could use what I built [ref:4].',
        'Problems I spot and own: in research I set myself the target of following '
        'a single nanowire growing with X-rays and was the first worldwide to do it '
        '[ref:5]. In 2026 I turned every course project into a full product [ref:3] '
        '— and each one starts from a problem I ran into myself.',
    ),
    traits=(
        ('Honesty as an engineering requirement',
         'A row in my systems never lies about what produced it. A judge that '
         'cannot be reached refuses to score, a fitted number is labelled fitted, '
         'my prompt-injection defence publishes its miss rate, and a negative '
         'result is reported as the result.'),
        ('Learning new fields fast',
         'From physics to production data science, and from there to LLM systems. '
         'My supervisors called it “a highly motivated and fast learner” [ref:5] '
         'and running a new microscope alone “within a month” [ref:6].'),
        ('Hard problems and teaching',
         'Two things make me lose track of time: an ambiguous problem that has not '
         'yielded yet, and explaining a hard thing until the room gets it. I teach '
         'data science at DHBW Stuttgart as a way of thinking — break the problem '
         'down, test the gut feeling with data, tie every result to a decision — '
         'and train company teams on RAG.'),
        ('Connecting people',
         'I founded three communities — in Siegen, in Berlin and for professionals '
         'around Lake Constance — which taught me to see what people are good at '
         'and put them in the right place. Away from the screen: football, martial '
         'arts, chess, swing dancing and philosophy.'),
    ),
    location='Radolfzell am Bodensee, Germany — about an hour from Zurich. '
             'German citizen (EU); open to relocating.',
    availability='Available from 1 January 2027 · no notice period',
    languages='German C1 · English C2 · Persian native',
    email='s.moha.m.kashani@gmail.com',
    timezone='Europe/Berlin',
    links=(
        Link('GitHub', 'https://github.com/S-Moha-M-Kashani', 'github'),
        Link('LinkedIn', 'https://www.linkedin.com/in/moha-kashani', 'linkedin'),
        Link('Google Scholar',
             'https://scholar.google.com/citations?user=_1pmYbIAAAAJ', 'book'),
        Link('Recorded talk',
             'https://www.youtube.com/watch?v=VDOlQLBfEfU&t=2151s', 'play'),
    ),
    stats=(
        Stat('daily planning time cut', '96%', '2 hours to 5 minutes, automated end to end'),
        Stat('years in production', '4', 'the data platform I built alone, ERP to ML'),
        Stat('automated tests', '12,000+', 'across my own 2026 projects'),
        Stat('peer-reviewed papers', '11', '8 from the Ph.D.; Magna Cum Laude'),
    ),
)
