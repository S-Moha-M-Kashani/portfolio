"""What I can do, at the level I can actually do it.

The last group is deliberate. A skills list with no edges is a skills list
nobody can calibrate, so the honest limits are on the page next to the claims.
"""
from __future__ import annotations

from ..models import Publication, SkillGroup

SKILLS: tuple[SkillGroup, ...] = (
    SkillGroup(
        'Languages & data',
        ('Python (expert)', 'SQL — MSSQL, PostgreSQL, SQLite', 'Cypher / Neo4j',
         'JavaScript (no-framework frontends)', 'MATLAB', 'Java, Spring Boot (2021)'),
    ),
    SkillGroup(
        'Machine learning & forecasting',
        ('scikit-learn', 'PyTorch', 'Prophet', 'Temporal Fusion Transformer',
         'XGBoost', 'clustering & segmentation', 'mathematical optimisation',
         'rolling-origin backtesting', 'calibration & interval coverage'),
    ),
    SkillGroup(
        'LLM & agent engineering',
        ('LangChain 1.x (create_agent)', 'LangGraph', 'Google ADK', 'MCP servers',
         'hybrid retrieval — BM25 + dense with RRF', 'rerankers, HyDE, query expansion',
         'semantic chunking', 'LoRA / PEFT fine-tuning', 'prompt-injection defence',
         'Ollama and local models'),
    ),
    SkillGroup(
        'Evaluation & measurement',
        ('RAGAS', 'deepeval / GEval', 'LLM-as-judge with judge screening',
         'ground-truth corpus design', 'error bars and comparability groups',
         'golden-file tripwires', 'hallucination guardrails'),
        note='The part of the work I would most like to be hired for.',
    ),
    SkillGroup(
        'Systems & delivery',
        ('FastAPI', 'Streamlit', 'Docker & Compose', 'GitHub Actions',
         'Bitbucket Pipelines', 'private PyPI packaging', 'uv', 'pytest & Playwright',
         'FAISS, Chroma, SQLite FTS5', 'OIDC auth and per-account isolation'),
    ),
    SkillGroup(
        'Cloud & infrastructure',
        ('AWS — EC2, ECR, IAM; RDS and S3 basics', 'GCP Cloud Run',
         'Kubernetes fundamentals'),
        note='Labelled foundational on purpose: I deploy and operate, I am not a '
             'platform engineer.',
    ),
    SkillGroup(
        'Research & scientific computing',
        ('pipelines over 500+ GB of 2D/3D data', 'X-ray diffraction analysis',
         'image preprocessing and feature extraction', 'uncertainty quantification',
         'signal processing', 'Power BI', 'Plotly'),
    ),
    SkillGroup(
        'Where my edges are',
        ('Azure ecosystem depth', 'cloud beyond foundational AWS',
         'Kubernetes beyond the fundamentals',
         'fine-tuning on original datasets — my runs used tutorial data'),
        note='Written down so nobody has to discover them in week three.',
    ),
)

PUBLICATIONS: tuple[Publication, ...] = (
    Publication(
        'X-ray Diffraction Analysis of the Angular Stability of Self-Catalyzed '
        'GaAs Nanowires for Solar-Light-Harvesting and LED Applications',
        'ACS Applied Nano Materials 2(2), 689–699', '2019',
    ),
    Publication(
        'In situ Monitoring of MBE Growth of a Single Self-Catalyzed GaAs '
        'Nanowire by X-ray Diffraction',
        'The Journal of Physical Chemistry C 125(41), 22724–22732', '2021',
    ),
    Publication(
        'Forecast-Driven Customer Segmentation: A Practical Approach to Loyalty '
        'and Value',
        'Under review', '2026',
        note='The write-up of the allsafe segmentation work; its public-data code is Value Trajectory.',
    ),
    Publication(
        'Beyond Accuracy: Evaluating Forecasting Models for Business Decisions',
        'Article on LinkedIn, with a 37-slide companion deck', '2026',
        url='https://www.linkedin.com/pulse/beyond-accuracy-evaluating-forecasting-models-business-kashani-ovy5f/',
        note='Not peer-reviewed. The evaluation method grew into the Forecast Evaluation Field Guide.',
    ),
    Publication(
        'Peer-reviewed papers on Google Scholar',
        '11 papers in physics and materials science, 8 from the Ph.D.', '2008 — 2021',
        url='https://scholar.google.com/citations?user=_1pmYbIAAAAJ',
    ),
    Publication(
        'Prospects Evaluation: State of the Art',
        'Invited talk, DHBW Lörrach — recording on YouTube', '2023',
        url='https://www.youtube.com/watch?v=VDOlQLBfEfU&t=2151s',
        note='The one public artefact that shows the explaining, rather than claiming it.',
    ),
)
