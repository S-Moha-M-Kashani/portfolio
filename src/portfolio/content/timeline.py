"""The career, newest first, written result-first like the big-tech CV.

Titles and dates follow the canonical facts (2026-12-17 titles): Karakoo GmbH
contract work from 09.2026, DHBW lecturer, Intellimenta 04–06.2026 (ended),
Haeger as a five-month training (not client work), research from 02.2014.
Studies have their own chapter (`education.py`).
"""
from __future__ import annotations

from ..models import Milestone

MILESTONES: tuple[Milestone, ...] = (
    Milestone(
        period='09.2026 — present',
        title='Solution Engineer — AI & Data (contract-based)',
        place='Karakoo GmbH',
        body='I train company teams to build and evaluate retrieval-augmented '
             'generation with my own workbench, Raglab, and prepared two courses: '
             'AI Consultant (13 lectures) and Advanced Data Science (22 lectures). '
             'Alongside, I ship my own AI products — the Lab chapter below.',
        kind='work',
        tags=('RAG', 'training', 'products'),
        wins=(
            ('About 12,000 automated tests', 'across my own products, each started '
             'from a problem I ran into myself'),
        ),
    ),
    Milestone(
        period='04.2026 — present',
        title='University Lecturer (contract-based)',
        place='DHBW Stuttgart',
        body='Designed and teach “Applied Data Science for Industrial Engineering”: '
             'forecasting, optimisation and modern AI for dual-study students who '
             'work at Siemens, Porsche, TRUMPF, STIHL and Festo.',
        kind='teaching',
        tags=('teaching', 'forecasting', 'LLMs'),
        wins=(
            ('50+ hours, two cohorts, 55+ students', 'a course I designed from '
             'scratch, with practice and final exams in English and German [ref:8]'),
            ('“The first time in my studies that I really learned how to think”',
             'the feedback of one student; the class named “ask the right questions” '
             'and “structured thinking” as what they take with them [ref:9]'),
            ('300 open offers, time for 30 calls',
             'the case the course kept returning to: a written rule (value × chance '
             'to win), tested in euros against the old way, then improved step by step'),
        ),
    ),
    Milestone(
        period='06.2026 — 09.2026',
        title='AI Engineer (full-time training)',
        place='Turing College, Berlin',
        body='LLM applications, RAG, agents and LangGraph, deployment and AI '
             'security — 520 hours of learning plus about 1,000 hours of project work.',
        kind='study',
        tags=('LLMs', 'agents', 'evaluation'),
        wins=(
            ('Three capstone-size products instead of one', 'Lodestar, Language '
             'Coach and Raglab [ref:3]'),
            ('“Extraordinary”', 'my coach on turning open-ended problems into '
             'well-architected solutions [ref:3]'),
        ),
    ),
    Milestone(
        period='04.2026 — 06.2026',
        title='Solution Engineer (contract-based)',
        place='Intellimenta Analytics Inc., Canada',
        body='Worked on the next version of Sealed Intelligence, the company’s '
             'self-hosted enterprise AI: unstructured-data problems and client '
             'requirements turned into working prototypes.',
        kind='work',
        tags=('RAG', 'clients', 'prototypes'),
    ),
    Milestone(
        period='11.2021 — 03.2026',
        title='Senior Data Scientist',
        place='allsafe GmbH & Co. KG, Engen',
        body='The only data scientist at a manufacturer of load-securing systems '
             'for aerospace and logistics, working with the software engineers and '
             'with the CEO and CDO on the AI roadmap. I built the company’s data '
             'science and data engineering from the ground up [ref:2].',
        kind='work',
        tags=('forecasting', 'optimisation', 'RAG', 'platform'),
        wins=(
            ('Cut daily planning from 2 h to 5 min (~96%)', 'by automating it end to '
             'end with optimisation and ERP write-back'),
            ('Platform live in production for 4 years', 'built alone from ERP to SQL, '
             'BI and ML; every model a monitored service [ref:2]'),
            ('Credited with a significant contribution to sales', 'through customer '
             'segmentation and churn early warning [ref:1]; two invited talks'),
            ('Shaped the AI roadmap with the CEO and CDO', 'as one data scientist '
             'serving five departments, as Product Owner, without a team [ref:2]'),
            ('Fixed a problem nobody had assigned', 'traced a production quality '
             'problem to one critical dimension with a correlation analysis'),
            ('Made complex work usable', 'tools people outside tech could use '
             'directly [ref:4]; founded the data-science knowledge platform [ref:2]'),
        ),
    ),
    Milestone(
        period='05.2021 — 10.2021',
        title='Full-stack development training',
        place='Haeger Consulting, Bonn',
        body='Five months of full-time, intensive training in enterprise software — '
             'Java Spring Boot, React and SQL — and the clean-code and testing '
             'habits I have kept since. I left after the training for the allsafe '
             'role.',
        kind='study',
        tags=('backend', 'engineering'),
    ),
    Milestone(
        period='02.2014 — 04.2021',
        title='Research Scientist — Ph.D. and post-doc in physics',
        place='University of Siegen & Karlsruhe Institute of Technology',
        body='X-ray diffraction on self-catalysed GaAs nanowires for solar and LED '
             'applications, measured at the DESY, ESRF and DIAMOND synchrotrons. I '
             'wrote the programs that analysed the experiment data with “an '
             'exclusive eye for details” [ref:5] — automated pipelines over 500+ GB '
             'of 2D and 3D datasets.',
        kind='research',
        tags=('imaging', 'pipelines', 'statistics'),
        wins=(
            ('First worldwide', 'to follow a single nanowire growing with in-situ '
             'X-rays, a target I set myself — “an important milestone” for the whole '
             'BMBF project [ref:5]'),
            ('8 peer-reviewed papers, 9 posters, 2 talks', 'from 8 projects I '
             'proposed; won measurement time at three synchrotrons; contributed to '
             '~€1M of research funding'),
            ('New recipes for the whole team', 'invented growth recipes and settings '
             'that were “a profit for all other project members” [ref:5]'),
        ),
    ),
)
