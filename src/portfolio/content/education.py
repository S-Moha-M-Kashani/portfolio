"""Studies and distinctions, newest first.

Grades follow `App docs/.claude/09-canonical-facts.md`: Ph.D. Magna Cum Laude,
M.Sc. "Very Good" (never "Magna Cum Laude" or "highest Swedish grade"), B.Sc.
with two research awards. The "top 5%" line is only ever a quote from
Prof. Boutorabi's letter.
"""
from __future__ import annotations

from ..models import Degree, Honor, Link

DEGREES: tuple[Degree, ...] = (
    Degree(
        period='06.2026 — 09.2026',
        title='Certificate in AI Engineering (full-time)',
        place='Turing College, Berlin',
        grade='Completed with certificate',
        body='520 hours of learning plus about 1,000 hours of project work: LLM '
             'applications, RAG, agents with LangGraph, deployment on Cloud Run with '
             'Postgres and Langfuse, and AI security. Certificate ID TC26092510083.',
        distinctions=(
            'Turned every course project into a product the size of a final capstone '
            '— Lodestar, Language Coach and Raglab — instead of one [ref:3]',
            'Coach: operated “at a level well beyond expectations” [ref:3]',
        ),
    ),
    Degree(
        period='2015 — 2019',
        title='Ph.D. in Physics (Dr. rer. nat.)',
        place='University of Siegen & Karlsruhe Institute of Technology',
        grade='Magna Cum Laude',
        body='“Self-Catalyzed GaAs Nanowires: Controlled Growth and In-Situ '
             'Characterization by X-ray Diffraction of Individual Nanowires.” I grew '
             'the nanowires on silicon by molecular-beam epitaxy and measured them at '
             'the DESY, ESRF and DIAMOND synchrotrons.',
        distinctions=(
            'Thesis honoured with Magna Cum Laude [ref:5]',
            'First worldwide to follow a single semiconductor nanowire growing with '
            'in-situ X-ray diffraction — a target I set myself [ref:5]',
            '8 peer-reviewed papers, 9 posters and 2 conference talks; 8 research '
            'projects proposed, 4 of which formed the Ph.D.',
            'Fellowship of the House of Young Talents, Siegen (2019)',
            'Peer reviewer for ACS Applied Nano Materials and Journal of Crystal Growth',
        ),
        links=(Link('Dissertation', 'https://dspace.ub.uni-siegen.de/handle/ubsi/1738', 'book'),),
    ),
    Degree(
        period='2010 — 2014',
        title='M.Sc. in Physics (Nanophysics)',
        place='Lund University, Sweden',
        grade='Very Good',
        body='Two master theses of 30 ECTS each instead of one: gallium seed '
             'particles for nanowire growth (Lund Nanolab), and the catalytic activity '
             'of iron-oxide step sites (MAX IV synchrotron), where we found that only '
             'the step atoms split water.',
        distinctions=(
            'Thesis graded VG — “Very Good” [ref:6]',
            'VG in the scanning-tunnelling-microscopy course exam [ref:6]',
            'Ran the lab’s microscope on my own “within a month” [ref:6]',
        ),
    ),
    Degree(
        period='— 2009',
        title='B.Sc. in Materials Engineering (Industrial Metallurgy)',
        place='Iran University of Science and Technology, Tehran',
        grade='Two research awards',
        body='Part-time research in the university’s Casting Research Center '
             'alongside my courses [ref:7], and teaching assistant for two classes of '
             'about 100 students in total.',
        distinctions=(
            '“Consistent performance in the top 5% of his batch” [ref:7]',
            'Two awards in 2008, from the Talented Student Center and from the Dean '
            'of Materials Engineering, for outstanding student research',
            '3 peer-reviewed papers as first author, before graduating',
        ),
    ),
)

HONORS: tuple[Honor, ...] = (
    Honor('2026', 'Invited by Prof. Dr. Sven Seidenstricker to design and teach '
                  '“Applied Data Science for Industrial Engineering” at DHBW Stuttgart '
                  '[ref:8]'),
    Honor('2023, 2024', 'Invited talks at DHBW Lörrach (recorded) and DHBW Stuttgart '
                        'on customer analytics'),
    Honor('2019', 'Fellowship, House of Young Talents, University of Siegen — led to '
                  '2 peer-reviewed, high-impact publications (IF > 4)'),
    Honor('2019', 'Ph.D. Magna Cum Laude'),
    Honor('2008', 'Two research awards at Iran University of Science and Technology'),
    Honor('2003', 'Top 1% in Iran’s national university entrance exam (rank 2,705 of '
                  'about 500,000); full-tuition scholarship'),
    Honor('2001', 'Competed in Iran’s national Olympiads in mathematics and computer '
                  'science, working on university-level problems while still at school; '
                  'recognised with an award by my high school'),
)
