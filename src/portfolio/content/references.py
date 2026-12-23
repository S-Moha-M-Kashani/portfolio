"""The letters and recommendations, numbered for `[ref:N]` citations.

Every quote below was checked against the source: the PDFs in
`App docs/Credentials/` (read in full on 2026-12-23) and the two LinkedIn
recommendations as they stand on the profile. Quotes are verbatim; the allsafe
employment reference is German, so its lines are marked as translations.
Letters are never published: the page quotes them and offers the full letter
on request. Referees' phone numbers and email addresses never appear.

Order follows the CV references order: Igel, Traenkle, Valčiukas, König,
Pietsch, Knudsen, Boutorabi.
"""
from __future__ import annotations

from ..models import Reference

LINKEDIN_RECS = 'https://www.linkedin.com/in/moha-kashani/details/recommendations/'

REFERENCES: tuple[Reference, ...] = (
    Reference(
        num=1,
        who='Jürgen Igel',
        role='ppa., Business Development & Customer Relation, allsafe GmbH & Co. KG',
        kind='Letter of appreciation',
        date='02.2026',
        quote='“The profound and self-driven analysis of customer data … is '
              'increasing productivity in business development and sales impressively.”',
        quotes=(
            '“The profound and self-driven analysis of customer data and setup of '
            'analytical systems enabled our sales organization to work efficiently '
            'with concrete customer data knowledge.”',
            '“The availability of historic and actual customer data with the push of '
            'a button as well as creation of prediction scenarii for future customer '
            'behaviour is increasing productivity in business development and sales '
            'impressively.”',
        ),
    ),
    Reference(
        num=2,
        who='Carsten-Dominik Traenkle',
        role='Chief Digital Officer, allsafe GmbH & Co. KG',
        kind='Qualified employment reference (Arbeitszeugnis)',
        date='03.2026',
        quote='Built “the entire data-science and data-engineering foundation of '
              'the company from the ground up” as the solely responsible data '
              'scientist; performance met “our fullest recognition, without '
              'exception and in every respect”.',
        quotes=(
            'Built “the entire data-science and data-engineering foundation of the '
            'company from the ground up” over four years “as the solely responsible '
            'data scientist”.',
            'Took on “the role of Product Owner” for data-driven projects, '
            'coordinating internal departments, external partners and development '
            'teams, and guided junior data scientists.',
            'Initiated and established “a central knowledge platform for data science '
            'and data engineering”.',
            '“Exemplary initiative at all times”; “found excellent solutions to every '
            'problem, without exception”.',
            'His performance “met with our fullest recognition, without exception and '
            'in every respect”.',
        ),
        note='German original; the lines are translated.',
    ),
    Reference(
        num=3,
        who='Antanas Valčiukas',
        role='AI Engineering coach and mentor, Turing College',
        kind='LinkedIn recommendation',
        date='10.2026',
        quote='“His ability to turn open-ended, complex technical problems into '
              'well-architected engineering solutions was extraordinary.”',
        quotes=(
            '“He consistently operated at a level well beyond expectations.”',
            '“While most peers built individual agents for their coursework, Mohammad '
            'took on a vastly more ambitious challenge: he engineered raglab, a '
            'full-scale experimental laboratory and testing framework designed to '
            'benchmark, evaluate, and push the boundaries of RAG systems.”',
            '“His ability to turn open-ended, complex technical problems into '
            'well-architected engineering solutions was extraordinary.”',
            '“He would be an exceptional addition to any advanced AI engineering team.”',
        ),
        url=LINKEDIN_RECS,
    ),
    Reference(
        num=4,
        who='Matthias König',
        role='Product Manager, allsafe GmbH & Co. KG (a different team)',
        kind='LinkedIn recommendation',
        date='11.2026',
        quote='“Moha can build complex solutions and analyses that can easily be '
              'used by people outside tech- and development teams.”',
        quotes=(
            '“I have always enjoyed solving tricky problems with Moha. His excellent '
            'mind found solutions on various issues and problems.”',
            '“Moha can build complex solutions and analyses that can easily be used by '
            'people outside tech- and development teams.”',
        ),
        url=LINKEDIN_RECS,
    ),
    Reference(
        num=5,
        who='Prof. Dr. Dr. h.c. Ullrich Pietsch',
        role='Ph.D. supervisor, Solid-State Physics, University of Siegen',
        kind='Recommendation letter',
        date='07.2020',
        quote='Realised the in-situ X-ray diffraction experiment during the growth of '
              'a single semiconductor nanowire “as the first person worldwide” — '
              '“an important milestone in the realization of the entire BMBF project”.',
        quotes=(
            '“He invented new recipes and parameter settings”; his “achievements were '
            'a profit for all other project members”.',
            '“He was successful in realizing the in-situ XRD experiment during the MBE '
            'growth of a single semiconductor nanowire, as the first person worldwide.”',
            'Analysed “Terabyte-sized data” with programs he developed, showing “an '
            'exclusive eye for details and an analytical mind”.',
            'A Ph.D. thesis “honored with a Magna Cum Laude”.',
            '“A proactive team player”; “a highly motivated and fast learner person”.',
        ),
    ),
    Reference(
        num=6,
        who='Dr. Jan Knudsen',
        role='Master-thesis supervisor, Synchrotron Radiation Research, Lund University',
        kind='Recommendation letter',
        date='02.2014',
        quote='“Within a month he learned to operate our STM setup independently, '
              'which truly impressed me.”',
        quotes=(
            'Defended his thesis and “got VG (B) for his work”; also VG in the '
            'scanning-tunnelling-microscopy course exam.',
            '“Within a very short period of time SMMK was able to use new surface '
            'science techniques independently.”',
            '“Within a month he learned to operate our STM setup independently, which '
            'truly impressed me.”',
            '“An excellent team player”; “an enthusiastic physicist with a large '
            'academic potential”.',
        ),
    ),
    Reference(
        num=7,
        who='Prof. S.M.A. Boutorabi',
        role='Professor, Iran University of Science and Technology',
        kind='Recommendation letter',
        date='B.Sc. years',
        quote='“His aptitude shows in his consistent performance in the top 5% of '
              'his batch.”',
        quotes=(
            '“Consistent performance in the top 5% of his batch.”',
            '“Intense self-motivation, organizational skills and diligence in learning '
            'new things and performing research.”',
            '“Prowess in linking mathematical models with reality.”',
            'Handled “complex scientific installations such as ‘high temperature '
            'induction furnace’ … with impeccable dexterity”; “well-loved by his peers”.',
        ),
    ),
    Reference(
        num=8,
        who='Prof. Dr. Sven Seidenstricker',
        role='Professor, International Technical Sales, DHBW Stuttgart',
        kind='Public LinkedIn comment',
        date='04.2026',
        quote='“Your contribution to educating our students in the International '
              'Technical Sales program at DHBW Stuttgart is invaluable.”',
        quotes=(
            '“I truly appreciate your commitment and impact.”',
            '“Your contribution to educating our students in the International '
            'Technical Sales program at DHBW Stuttgart is invaluable.”',
            '“You’re equipping them with critical data-driven skills and pushing them '
            'significantly forward.”',
        ),
        url='https://www.linkedin.com/feed/update/urn:li:activity:7452298722090213376/',
    ),
    Reference(
        num=9,
        who='My students, cohorts IV1 and IV2',
        role='Industrial engineering (sales focus), DHBW Stuttgart',
        kind='End-of-course feedback, shared in a public LinkedIn post',
        date='11.2026',
        quote='“The first time in my studies that I really learned how to think.”',
        quotes=(
            '“The first time in my studies that I really learned how to think.”',
            'Asked what they would take with them: “Ask the right questions.” · '
            '“Structured thinking.” · “Preparing data is the biggest key.” · '
            '“GenAI is not always the best choice.”',
        ),
        url='https://www.linkedin.com/feed/update/urn:li:activity:7532722640093036544/',
        note='Answers given in the last class; quoted from my own post.',
    ),
)

BY_NUMBER = {reference.num: reference for reference in REFERENCES}
