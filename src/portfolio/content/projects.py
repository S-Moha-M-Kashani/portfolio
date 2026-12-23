"""The portfolio itself, every project as problem → built → result.

Two chapters. `lab` is Moha's own code — his IP, some of it public, most of it
private and shown here as excerpts. `production` is what ran at allsafe:
employer IP, described and never quoted. `portfolio.check` refuses to build if
a private or employer project ever acquires a link.

Numbers come from `App docs/About Me/08-Portfolio.md` (code audits, 2026-12-10)
and, for the December 2026 projects, from the repositories themselves
(2026-12-23). Where a number has limits, the limits are part of the entry.
Case studies that began in job applications never name the company.
"""
from __future__ import annotations

from ..models import Metric, Project, Visibility

GH = 'https://github.com/S-Moha-M-Kashani'
FIELD_GUIDE = 'https://s-moha-m-kashani.github.io/forecast-evaluation-field-guide'

PROJECTS: tuple[Project, ...] = (
    # ---------------------------------------------------------------- lab ---
    Project(
        slug='raglab',
        title='Raglab',
        kicker='A RAG workbench where architecture is decided by measurement, never by taste.',
        summary='Point it at a corpus with known answers and it builds, runs and '
                'scores whatever pipeline you configure — then shows the evidence and '
                'leaves the decision to you, or to another agent over MCP.',
        problem='Every RAG system I built — at allsafe, in Lodestar, in the Language '
                'Coach — needed chunking, embedding and retrieval choices, and each was '
                'settled by habit or taste.',
        built='A workbench that scores every stage of a RAG pipeline against ground '
              'truth on four judged metrics, screens the judges on held-out data first, '
              'and serves the whole lab to other AI agents over MCP (17 tools).',
        result='~1,950 automated tests and 823 commits; seven test sets in four '
               'languages; it refuses to name a winner inside the error bars. My coach '
               'called the work extraordinary [ref:3].',
        chapter='lab',
        visibility=Visibility.PRIVATE,
        period='2026',
        scale='823 commits · v1.3.0 · ~1,950 tests · Docker · GitHub Actions · MCP server',
        tags=('RAG', 'evaluation', 'agents', 'MCP'),
        stack=('Python 3.13', 'FastAPI', 'LangChain', 'LangGraph', 'RAGAS',
               'SQLite', 'Docker', 'Playwright'),
        body=(
            'Every stage of the pipeline is a knob — split plan, embedder, summary '
            'hierarchy, retriever, fusion, reranker, grader, generator — and every '
            'knob is a config field scored against ground truth by four judged '
            'metrics: faithfulness, answer relevancy, context precision and context '
            'recall. Everything else is reported and does not vote.',
            'The four commands are the method, in order. `raglab-judgescreen` grades '
            'the candidate judges on a held-out task with known answers before the '
            'sweep, because screening them afterwards is judge-shopping. '
            '`raglab-sweep` moves one knob at a time with the answerer never its own '
            'judge. `raglab-export` builds one page per question out of what the '
            'record already stored. `raglab-leaderboard` ranks, and refuses to.',
            'I use it to teach company teams how to evaluate RAG, and an AI Advisor '
            'tab proposes a first configuration for a new corpus — which the team '
            'still measures before trusting.',
        ),
        highlights=(
            'Rankings are valid only inside a comparability group — same dataset, '
            'same questions, same judge — and no winner is named when the lead sits '
            'inside the combined error.',
            'A model the backend does not serve is refused, never quietly substituted; '
            'a judge that cannot be reached refuses to score rather than passing.',
            'While most peers built single agents, this was a full experimental '
            'laboratory and testing framework for RAG [ref:3].',
        ),
        metrics=(
            Metric('Two top pipelines on a 112-question Farsi corpus (09.2026)',
                   '0.6774 ± 0.020 against 0.6743 ± 0.022 — no winner named',
                   'The lead is inside the combined error, so the lab names no winner. '
                   'Measured against the answer keys of September 2026.'),
            Metric('Retrieval recall by question difficulty',
                   '0.849 easy · 0.804 medium · 0.686 hard, against a 0.787 average',
                   'One run, one corpus. Most other ledger rows are smoke runs and '
                   'prove nothing.'),
        ),
        excerpts=('raglab-verdict', 'raglab-judgescreen', 'raglab-judge-test'),
        note='Private repository — available on request. The excerpts below are real '
             'files from it.',
    ),
    Project(
        slug='lodestar',
        title='Lodestar',
        kicker='An agentic planning board: the AI proposes, the human approves every change.',
        summary='One board for a whole life — questions, problems, tasks, ideas, dreams '
                'and habits, filed by life area — with hybrid retrieval over it, running '
                'on your own machine.',
        problem='My ideas and plans kept disappearing, because every board assumed a '
                'project, a sprint and a deadline.',
        built='A board where the assistant has no write path at all, a hand-written MCP '
              'server (JSON-RPC 2.0, no SDK), and 14 architecture decision records '
              'written before the code.',
        result='In daily use; 761 commits and ~610 tests; it publishes its own '
               'prompt-injection miss rate (3 of 12 attacks got through) instead of '
               'hiding it. Open source under MIT.',
        chapter='lab',
        visibility=Visibility.PUBLIC,
        url=f'{GH}/lodestar',
        period='2026',
        scale='761 commits · 14 ADRs · ~610 tests + a Playwright journey · MIT licence',
        tags=('agents', 'RAG', 'security', 'product'),
        stack=('Node.js', 'SQLite / PostgreSQL', 'Python (FastAPI + LangGraph)',
               'Ollama', 'vanilla JS', 'Playwright'),
        body=(
            'Seven views over one board — Board, Backlog, a semantic map, an '
            'Eisenhower matrix, an Areas radar, a GTD review and the Assistant — in '
            'vanilla HTML, CSS and JavaScript on a near-zero-dependency Node server. '
            'The AI “brain” is Python (FastAPI + LangGraph) and defaults to a local model.',
            'It grew towards an operable product rather than more AI: a SQLite to '
            'PostgreSQL seam with an idempotent copy, loopback binding with an exact '
            'host allowlist, a server that refuses to boot without a password hash, '
            'and a protected trace page that shows the exact envelope sent to the model.',
            'A card the assistant invents waits for approval; an edit it suggests opens '
            'in the ordinary dialog for you to change. Destroying a card takes two '
            'deliberate acts.',
        ),
        highlights=(
            'Started as a Turing College sprint and exceeded it by an order of '
            'magnitude [ref:3].',
            'Fourteen dated architecture decision records, several amended where '
            'reality disagreed.',
        ),
        metrics=(
            Metric('Prompt-injection defence, measured rather than asserted',
                   '3 of 12 payloads got through, written into the repository',
                   'Twelve payloads is a small suite; it is a floor on the problem, '
                   'not a security certification.'),
        ),
        excerpts=('lodestar-adr',),
        note='Public on GitHub under the MIT licence.',
    ),
    Project(
        slug='nosrat-coach',
        title='Language Coach',
        kicker='A voice tutor with memory: nothing said last time is lost.',
        summary='Turing College capstone (repository `nosrat_coach`). Every message is '
                'kept, indexed and brought back to the current question; answers are '
                'grounded in the learner’s own history and recurring mistakes.',
        problem='Tutors and chat assistants forget the last session, so the same '
                'mistake is corrected twice and nothing accumulates.',
        built='Memory of everything the learner said (PostgreSQL keyword + Chroma '
              'vector search, an LLM judge on what is retrieved), three curriculum '
              'agents over 1,743 CEFR topics, and quiz questions kept only after a '
              'second blind model solves them.',
        result='Grew from a course project into a multi-account product — deny-by-'
               'default access, consent receipts, spend reserved before every paid '
               'call; ~2,740 Python tests; an unreliable AI pronunciation judge '
               'replaced by a deterministic check.',
        chapter='lab',
        visibility=Visibility.PRIVATE,
        period='2026',
        scale='717 commits · ~2,740 Python tests · multi-tenant · mobile-first PWA',
        tags=('LLMs', 'voice', 'agents', 'multi-tenant'),
        stack=('Python', 'LangGraph', 'PostgreSQL', 'Chroma', 'Kuzu', 'Whisper',
               'Piper TTS', 'OIDC', 'Docker'),
        body=(
            'A learner studies English, French, German or Spanish and the tutor '
            'explains in English, Persian or German. One registry module declares the '
            'languages, so adding one is a row plus a corpus, not a sweep through the '
            'codebase.',
            'Sign-in through any OIDC issuer, deny-by-default authorisation on every '
            'API route, per-account row ownership, per-account spend caps and a test '
            'suite that fails if a query ever reaches across accounts.',
            'Practice is spaced on a 1/3/7/16/35/90-day ladder, graded on the server, '
            'and spoken answers are checked word by word against the transcript.',
        ),
        highlights=(
            'Model-written test questions are solved by a second, blind model before '
            'they are kept; ambiguous ones are dropped.',
            'The memory sidebar shows which memories were retrieved and why.',
        ),
        excerpts=('nosrat-isolation',),
        note='Private repository. It holds real personal learning data, so it stays '
             'private until a full scrub — the excerpt below is a test file.',
    ),
    Project(
        slug='forecast-field-guide',
        title='Forecast Evaluation Field Guide',
        kicker='How to judge a forecast by what a wrong forecast costs — not only by its error.',
        summary='An open-source guide from error scores to business decisions, tested '
                'with eight forecasts over a full year of grocery retail, with an '
                'interactive guide, course, slides and explorers.',
        problem='How to judge a forecast for an ordering decision was scattered across '
                'papers, and missing as one clear document.',
        built='Eight forecasts over 13 rolling 28-day periods plus a final test, a '
              'written winner rule with stress tests, significance checks and an '
              'order-cost analysis.',
        result='Tuned gradient boosting won (yearly WAPE 14.9% vs 18.8% for the weekday '
               'average); ordering at the cost level lowered fresh-food order cost by '
               '8–9% in backtests.',
        chapter='lab',
        visibility=Visibility.PUBLIC,
        url=f'{GH}/forecast-evaluation-field-guide',
        period='2026',
        scale='220 commits · 178 tests · MIT licence · live guide, slides and explorers',
        tags=('forecasting', 'evaluation', 'decisions'),
        stack=('Python 3.13', 'pandas', 'Prophet', 'statsforecast', 'scikit-learn',
               'Plotly', 'Jupyter'),
        body=(
            'It starts where most forecasting write-ups stop: an error score is not a '
            'decision. The guide prices the two mistakes — too much stock and too '
            'little — first, then picks the metric, then the model.',
            'Eight forecasts, from a weekday average to a Temporal Fusion Transformer, '
            'run over 13 rolling 28-day periods and a final test on one year of public '
            'grocery data. The winner rule was written down and stress-tested, and '
            'gaps inside the noise are reported as no difference.',
            f'Live guide: {FIELD_GUIDE}/field_guide.html — slides: '
            f'{FIELD_GUIDE}/metrics_slides.html',
        ),
        highlights=(
            'Tuned gradient boosting beats every rival except the TFT in at least 12 '
            'of 13 periods; the TFT is not separable from it.',
            'With history from June 2015, Prophet (16.1%) and gradient boosting (15.7%) '
            'move close together — the guide shows that too.',
        ),
        metrics=(
            Metric('Yearly WAPE, eight forecasts',
                   'tuned gradient boosting 14.9% vs 18.8% for the weekday average; '
                   '12.2% on the final test',
                   'One grocery chain and one Christmas; the winner rule was written '
                   'after a first look at the scores, and tuned models were tuned on '
                   'the scoring periods.'),
            Metric('Fresh-food order cost when ordering at the cost level',
                   '−8% (tuned gradient boosting), −9% (TFT)',
                   'Backtests with assumed prices — not money saved at a real shop.'),
        ),
        note='Public on GitHub under the MIT licence, with a live guide.',
    ),
    Project(
        slug='market-lens',
        title='Market Analyzer',
        kicker='Honest forecast ranges for markets, and a track record that scores every one.',
        summary='Repository `market_lens`: quantile forecasts at four horizons for '
                'equities, indices and crypto, an append-only ledger and a calibration '
                'page. A research tool, not advice.',
        problem='Market tools show one confident line and never check it afterwards.',
        built='Quantile forecasts at four horizons from a simple baseline that every '
              'ML model (11 research arms, incl. XGBoost, GARCH and a TFT) must beat; '
              'an append-only ledger scores every past forecast.',
        result='~5,300 tests, none touching the network; I audited my own code, found '
               'three serious bugs and fixed them; a detector’s miss rate measured '
               '(~1% over 600 runs) and published.',
        chapter='lab',
        visibility=Visibility.PRIVATE,
        period='2026',
        scale='379 commits · ~5,300 tests · trigger-enforced ledger · point-in-time data',
        tags=('forecasting', 'calibration', 'guardrails'),
        stack=('Python', 'FastAPI', 'SQLite', 'ECharts', 'Docker'),
        body=(
            'Four horizons — 8 hours, 5 days, 4 weeks, 6 months — each a fan of '
            'quantiles with a scored history: interval coverage and Winkler score, '
            'backtest and live never merged.',
            'The served model is still the baseline, on purpose. A separate research '
            'harness with purge-and-embargo splits holds 11 forecasting arms and names '
            'no winner on too few independent windows.',
            'The assistant that explains a forecast sits behind a mechanical guardrail: '
            'every number it writes is re-derived against the injected context.',
        ),
        highlights=(
            'A point-in-time store records when each figure was learned, so there is '
            'no look-ahead by construction.',
            'A written self-audit, then seven fix sessions with recorded evidence.',
        ),
        excerpts=('marketlens-guardrail',),
        note='Private repository — available on request.',
    ),
    Project(
        slug='value-trajectory',
        title='Value Trajectory',
        kicker='Customer segments that say where a customer is heading, not only where they were.',
        summary='The research code behind my customer-segmentation paper: classic LRFM '
                'plus a 12-month growth forecast per customer, checked against what '
                'customers really did next.',
        problem='Loyalty segments describe the past; sales needs to know which '
                'customers are about to grow or fade.',
        built='A registry of datasets and forecasters, a reproduction of the paper, a '
              'backtest of 7 forecasters (12 cut-offs plus a locked final year), and an '
              'evaluation of the labels against real outcomes with bootstrap intervals '
              'and Holm correction.',
        result='On held-out customers it spots clear movers better than the classic '
               'loyalty matrix on two public datasets (MCC 0.41 vs 0.04 and 0.23 vs '
               '0.14, both significant).',
        chapter='lab',
        visibility=Visibility.PRIVATE,
        period='2026',
        scale='14 commits · 90 tests · two public datasets · pre-fixed settings',
        tags=('customer analytics', 'forecasting', 'research'),
        stack=('Python', 'pandas', 'scikit-learn', 'Prophet', 'Jupyter', 'uv'),
        body=(
            'It is the public-data successor of the segmentation I ran in production '
            'at allsafe, which sales credited with a significant contribution [ref:1].',
            'Settings were fixed before the hold-out was opened, simple baselines run '
            'beside every model, and the hold-out is scored once.',
        ),
        metrics=(
            Metric('Spotting clear movers on held-out customers (MCC)',
                   '0.411 vs 0.035 (B2B parts) · 0.227 vs 0.138 (Iowa liquor)',
                   'Only this metric is significant after Holm correction. For decline '
                   'AUC the gain is not significant, and on capture@10 it is worse on '
                   'Iowa. The forecaster-choice rule came after the forecast errors '
                   'were known.'),
        ),
        note='Private until the paper is published — available on request.',
    ),
    Project(
        slug='rag-field-guide',
        title='RAG Evaluation Field Guide',
        kicker='How to judge a RAG system by measurement — work in progress.',
        summary='The sister of the forecasting guide: literature, a measured study with '
                'known answers, and replication on other corpora and a second model, '
                'run on Raglab.',
        problem='Advice on RAG settings mostly comes from blog posts and taste, with '
                'nothing you can check.',
        built='Three layers of evidence with dated hypotheses: a judge never grades '
              'its own model’s answers, every number is read from the run outputs, '
              'and the build marks every value that is not measured yet.',
        result='In progress: the judge has been chosen on a screening (accuracy 0.85 on '
               '20 items); the study runs are under way. No findings are claimed yet.',
        chapter='lab',
        visibility=Visibility.PRIVATE,
        period='2026',
        scale='21 commits · 129 tests · started 12.2026',
        tags=('RAG', 'evaluation', 'research'),
        stack=('Python 3.13', 'Raglab over MCP', 'pytest', 'HTML/SVG'),
        note='Not published yet — it will be open source once the measurements are in.',
    ),
    Project(
        slug='proposal-search',
        title='Proposal reference search',
        kicker='Which search finds the right past proposals for a new customer inquiry?',
        summary='A measurement prototype on a synthetic corpus of 60 documents and 30 '
                'inquiries in German and English, with relevance known by construction.',
        problem='A team answering inquiries needs its best past proposals and project '
                'references fast — and nobody had measured which search finds them.',
        built='Keyword, semantic and hybrid search compared side by side, an upper '
              'bound from flawless “project cards”, and a local-LLM query rewrite that '
              'never sees the documents; means reported with 95% bootstrap ranges.',
        result='The query rewrite lifted nDCG@5 from 0.32 (hybrid) to 0.66 — above even '
               'the flawless-card upper bound of 0.44.',
        chapter='lab',
        visibility=Visibility.PRIVATE,
        period='12.2026',
        scale='60 documents · 30 inquiries · DE/EN decks built from the results file',
        tags=('RAG', 'search', 'evaluation'),
        stack=('Python', 'rank-bm25', 'sentence-transformers (e5)', 'Ollama'),
        metrics=(
            Metric('nDCG@5 with 95% bootstrap range',
                   'BM25 0.36 · semantic 0.27 · hybrid 0.32 · hybrid + LLM rewrite 0.66 '
                   '(0.56–0.76)',
                   'Invented data, 30 inquiries, small local models, no reranker; the '
                   'quality of the final answers was not evaluated.'),
        ),
        note='A case study; private.',
    ),
    Project(
        slug='prompt-workbench',
        title='prompt-workbench',
        kicker='An LLM configuration you can defend — and its price, at live rates.',
        summary='A workspace for reaching a prompt, a framework, a model, its settings '
                'and the evaluation thresholds that say whether it still works.',
        problem='A prompt alone is not a deliverable, and nobody was choosing the '
                'framework, model and settings by evidence or by cost.',
        built='Sweeps across prompts, models, parameters and frameworks with DeepEval '
              'metrics at thresholds that move into the shipping project’s tests, and '
              'live provider prices shown before anything is spent.',
        result='The cheapest configuration that works becomes arithmetic; 381 tests; '
               'an up-front verdict on whether the job should be a prompt at all.',
        chapter='lab',
        visibility=Visibility.PUBLIC,
        url=f'{GH}/prompt-workbench',
        period='2026',
        scale='v0.3.0 · 41 commits · 381 tests · deepeval behind an optional extra',
        tags=('LLMs', 'evaluation', 'cost'),
        stack=('Python', 'Streamlit', 'deepeval', 'LangChain', 'LangGraph'),
        body=(
            'The measured unit is one round of an LLM call, and the framework is part '
            'of the configuration: a bare SDK call, a LangChain agent and a LangGraph '
            'node differ in latency and tokens far more than a rephrasing does.',
        ),
        note='Public on GitHub. Early-stage and labelled as such.',
    ),
    Project(
        slug='rag-approaches',
        title='Retrieval Ablation Lab',
        kicker='Eleven retrieval approaches, then 773 cells of ablation — and a correction I published.',
        summary='Repository `rag_approaches`: which retrieval techniques actually help, '
                'one change at a time, on a self-built corpus of 4,341 Wikipedia articles.',
        problem='Blog posts disagree on which retrieval techniques actually help.',
        built='An 11-approach ablation (one change at a time) and a 773-cell splitting '
              'study, with ground truth from Wikipedia’s category system, cached runs '
              'and golden-file tripwires.',
        result='Caught that my own first conclusion was an averaging artefact and '
               'published the correction; its lessons became Raglab.',
        chapter='lab',
        visibility=Visibility.PRIVATE,
        period='07.2026',
        scale='773-cell ablation · 728 tests · 4,341-article corpus',
        tags=('RAG', 'evaluation', 'research'),
        stack=('Python', 'FAISS', 'BM25', 'rerankers'),
        metrics=(
            Metric('Filters plus LLM reranking, over 68 biography documents',
                   '1.000 overall, 10 of 10 queries perfect',
                   'Fitted, not a generalisation estimate: tuned against those same ten '
                   'queries with nothing held out — the write-up says so in bold.'),
        ),
        note='Private repository — available on request.',
    ),
    Project(
        slug='stock-direction-tft',
        title='Stock Direction Test',
        kicker='An honest negative result: the transformer had no skill, and that is the finding.',
        summary='Could the Temporal Fusion Transformer I built for production forecasts '
                'call the daily direction of a stock?',
        problem='Daily returns are noisy enough that a lucky number looks convincing.',
        built='A leakage-proof test bench: era splits, training-only scalers, causal '
              'features, an always-up baseline and a skill gate.',
        result='No measurable skill (AAPL 60.2% vs 58.9% always-up, p = 0.42; 0 of 12 '
               'tickers passed), reported as the finding instead of tuned until it '
               'looked good.',
        chapter='lab',
        visibility=Visibility.PRIVATE,
        period='09.2026',
        scale='~98 tests · one Docker image for app, trainer and tests',
        tags=('forecasting', 'evaluation', 'research'),
        stack=('Python', 'PyTorch', 'Streamlit', 'Docker'),
        note='Private repository — available on request.',
    ),
    Project(
        slug='interview-coach',
        title='Interview Practice Coach',
        kicker='Rehearse for a real job ad with a coach that knows my own projects.',
        summary='A prep pack and a coaching chat for a specific job ad, grounded in my '
                'own project write-ups.',
        problem='Generic interview prep knows neither the job nor the projects I can '
                'actually talk about.',
        built='Five prompt techniques, a DeepEval judge panel, a layered safety guard, '
              'and in-app settings sweeps with repeated runs and a reference run.',
        result='378 tests and strict typing; the sweeps showed the differences sat '
               'within judge noise — reported as such.',
        chapter='lab',
        visibility=Visibility.PRIVATE,
        period='2026',
        scale='189 commits · 378 tests · strict mypy',
        tags=('LLMs', 'evaluation'),
        stack=('Python', 'Streamlit', 'deepeval', 'SQLite', 'Docker'),
        note='The working copy is private. An older version is public under a '
             'repository name I am changing, so it is not linked here.',
    ),
    Project(
        slug='course-studio',
        title='course_studio',
        kicker='The teaching workspace behind my DHBW course, with a real PowerPoint round trip.',
        summary='A local-first studio that turns scattered notes into lectures, versions '
                'them, and produces decks I can still edit in PowerPoint.',
        problem='A semester of three-hour lectures meant scattered notes, agendas and '
                'slides, and nothing that kept them in step.',
        built='Zero-dependency Python with read-only, sandboxed model calls, native '
              'PowerPoint export with a round trip (edit, upload, diff, adopt as a new '
              'version), and a spend cap enforced under one lock.',
        result='Built the whole DHBW course here — 12 lectures, practice exams and a '
               'final exam in two languages — plus two further courses (34 lectures).',
        chapter='lab',
        visibility=Visibility.PRIVATE,
        period='2026',
        scale='227 commits · 480 tests · zero Python dependencies',
        tags=('teaching', 'tooling', 'local-first'),
        stack=('Python (stdlib only)', 'SQLite', 'python-pptx', 'Codex/Claude CLI'),
        note='Private repository — it carries course material for a live lecture.',
    ),

    # --------------------------------------------------------- production ---
    Project(
        slug='ekp',
        title='Purchasing forecasts (EKP)',
        kicker='Forecasts buyers actually ordered from — notebook to package to API to dashboard.',
        summary='Item-level demand forecasts for every purchased part, turned into '
                'monthly order proposals.',
        problem='Buyers ordered from experience and spreadsheets, with no forecast '
                'they could check.',
        built='A versioned forecasting package on a private PyPI, a FastAPI backend '
              'that forecast thousands of articles in parallel, an order-proposal engine '
              'and a German dashboard written for buyers.',
        result='Item-level forecasts live for purchasing, in production for years; '
               'Prophet chosen over a transformer track by backtest, not by fashion.',
        chapter='production',
        visibility=Visibility.EMPLOYER,
        period='allsafe · 2022 — 2026',
        scale='A pip package, a parallel FastAPI backend and a German Streamlit dashboard',
        tags=('forecasting', 'operations research', 'production'),
        stack=('Prophet', 'Temporal Fusion Transformer', 'FastAPI', 'Streamlit',
               'MSSQL', 'Docker', 'CI/CD'),
        body=(
            'Prophet used with judgment rather than defaults: logistic growth with a '
            'cap, a COVID regressor and per-month regressors, stale series zero-padded, '
            'and a hand-rolled rolling-origin backtest reporting MAPE and interval '
            'coverage.',
            'The part that made it useful was not the model. An order-proposal engine '
            'rolls forecast consumption against stock, minimum levels, minimum order '
            'quantities and lot sizes, and produces a proposal a buyer can approve or '
            'override.',
        ),
        highlights=(
            'The reference names forecasting and optimisation models for purchasing, '
            'production and demand planning among my core work [ref:2].',
            'The dashboard explains its own method on the page — built so people '
            'outside tech could use it [ref:4].',
        ),
        note='Employer code. Described here, never published — the architecture and '
             'the method are mine to explain, the source is not mine to share.',
    ),
    Project(
        slug='chargenverwaltung',
        title='Batch planning (Chargenverwaltung)',
        kicker='Cut daily production planning from 2 hours to 5 minutes (~96%).',
        summary='Reads the manufacturing proposals out of the ERP system, plans the '
                'batches by a strategy the planner picks, and writes the result back.',
        problem='A planner spent two hours a day copying ERP proposals into batches by '
                'hand, with transcription errors.',
        built='A FastAPI backend and Streamlit frontend with three planning strategies, '
              'an anti-corruption layer over the ERP fields, and transactional write-back.',
        result='Planning went from 2 hours to 5 minutes a day, and the manual '
               'transcription errors were gone.',
        chapter='production',
        visibility=Visibility.EMPLOYER,
        period='allsafe · 2023 — 2026',
        scale='Three planning strategies, transactional ERP write-back',
        tags=('optimisation', 'production', 'ERP'),
        stack=('FastAPI', 'Streamlit', 'Pydantic', 'ABAS ERP', 'MSSQL'),
        body=(
            'Three greedy strategies — smallest first, largest first, oldest first — '
            'so the planner chooses the policy and sees its consequence. Write-back is '
            'transactional, because a half-written plan is worse than no plan.',
        ),
        metrics=(
            Metric('Daily production planning, automated end to end',
                   '2 hours down to 5 minutes — about 96%',
                   'Measured on the production line it was built for.'),
        ),
        note='Employer code, fully my own work. Described, not shared.',
    ),
    Project(
        slug='segmentation',
        title='Customer analysis',
        kicker='From every manager an island to one shared, data-driven view of the customer.',
        summary='A suite of dashboards for regional and key account managers, started '
                'on my own initiative: early warning, life cycles, clustering, and new '
                'value and loyalty measures.',
        problem='Every manager worked as an island. Visit preparation took hours, and '
                'knowledge about customers was neither shared nor written down.',
        built='On my own initiative, a customer analysis in Power BI with Python, '
              'database management and machine learning behind it: early warning, life '
              'cycles, clustering, and new value and loyalty measures, combined with '
              'the managers’ own way of thinking. 20 managers gave feedback, and 4 '
              'champions tested every version.',
        result='One shared, data-driven view: similar customers are visible, managers '
               'team up, and sales and marketing strategy is set in the open. '
               'Most-viewed of 14 sales reports (29% of all views; 38 colleagues). '
               'Visit preparation takes 5–10 minutes instead of hours. Credited by '
               'sales leadership with a significant contribution to sales [ref:1].',
        chapter='production',
        visibility=Visibility.EMPLOYER,
        period='allsafe · 2022 — 2026',
        scale='13-step pipeline, silhouette-driven k, public-data rebuild',
        tags=('customer analytics', 'clustering', 'forecasting'),
        stack=('scikit-learn', 'Prophet', 'MSSQL', 'Neo4j', 'Power BI'),
        body=(
            'Classic recency-frequency-monetary scoring answers what a customer has '
            'been. Adding a per-customer forecast — and how predictable that customer '
            'is — answers where they are going, which is the question sales asks.',
            'My employment reference names this work: customer-value and loyalty '
            'models, LRFM with time-series forecasts [ref:2].',
        ),
        metrics=(
            Metric('Customer analysis, built from scratch',
                   'credited by sales leadership with a significant contribution to sales',
                   'Deliberately qualitative. A percentage figure circulated internally '
                   'that I could not substantiate to my own standard, so it is not here.'),
        ),
        note='Employer code; the public-data successor is Value Trajectory in the Lab.',
    ),
    Project(
        slug='allinfret-rag',
        title='Bilingual RAG over meeting minutes',
        kicker='Search people used: a from-scratch RAG over 125+ sales-meeting records.',
        summary='German and English question answering over a messy corporate Word '
                'archive, with citations back to the meeting a claim came from.',
        problem='Decisions lived in 125+ Word minutes nobody could search across, '
                'half of them in tables and text boxes.',
        built='A from-scratch RAG with no framework: lxml parsing that keeps tables and '
              'text boxes, metadata-aware embeddings, and a top-k the model chooses per '
              'question — my own idea.',
        result='Bilingual answers with citations, and personal names pseudonymised '
               'before anything reached the model.',
        chapter='production',
        visibility=Visibility.EMPLOYER,
        period='allsafe · 2024 — 2025',
        scale='Custom .docx parsing, metadata-aware embeddings, adaptive top-k',
        tags=('RAG', 'NLP', 'bilingual'),
        stack=('sentence-transformers', 'FAISS', 'lxml', 'Claude via corporate gateway',
               'spaCy'),
        highlights=(
            'Part of the NLP, LLM, semantic-search and chatbot work my reference lists '
            '[ref:2].',
        ),
        note='Employer code. Its honest gap is the retrieval evaluation it never had — '
             'which is exactly what Raglab now does.',
    ),
    Project(
        slug='stfq-stats',
        title='Process-capability engine',
        kicker='The statistics core of an in-house Minitab replacement for quality control.',
        summary='Cp, Cpk, yield and Anderson-Darling normality testing, researched from '
                'the literature and tested against reference datasets.',
        problem='Quality control depended on an external statistics tool, and a '
                'capability index is easy to compute wrongly.',
        built='The validated analytical core, with unit tests against published '
              'reference datasets; colleagues built the service and the PDF reports '
              'around it.',
        result='Numbers quality engineers could trust against the tool it replaced.',
        chapter='production',
        visibility=Visibility.EMPLOYER,
        period='allsafe · 2023',
        scale='Validated analytical core; colleagues built the service around it',
        tags=('statistics', 'quality', 'manufacturing'),
        stack=('Python', 'SciPy', 'NumPy', 'pytest'),
        note='Employer code, shared codebase — the statistics engine is mine, the '
             'service around it is my colleagues’ work.',
    ),
    Project(
        slug='qa-root-cause',
        title='Quality root-cause analysis',
        kicker='Fixed a problem nobody had assigned: one dimension behind the rejects.',
        summary='18 measurement points against pass/fail, to find what actually drove '
                'a quality problem on a product line.',
        problem='Parts failed inspection and nobody knew which of 18 measurements was '
                'to blame.',
        built='Decision-tree importances, a regression sweep that finds the acceptable '
              'tolerance band, and supplier-grouped error-bar plots.',
        result='Traced the problem to one critical dimension and gave quality a '
               'tolerance band to act on.',
        chapter='production',
        visibility=Visibility.EMPLOYER,
        period='allsafe',
        scale='18 measurement points · tolerance-band finder',
        tags=('statistics', 'quality', 'manufacturing'),
        stack=('Python', 'scikit-learn', 'pandas', 'matplotlib'),
        note='Employer code and data. A small sample, so it is a method, not a study.',
    ),
    Project(
        slug='tft-track',
        title='Deep-learning forecasts (TFT)',
        kicker='A transformer track run beside Prophet — and the backtest that chose Prophet.',
        summary='A Temporal Fusion Transformer adapted to real revenue and parts '
                'forecasting, with tabular and human-written text inputs.',
        problem='Would a deep-learning model beat the statistical forecasts in '
                'production?',
        built='100+ Lightning training runs with Optuna tuning on real company data.',
        result='The answer came from backtests: Prophet stayed in production; the '
               'architecture later powered my Stock Direction Test.',
        chapter='production',
        visibility=Visibility.EMPLOYER,
        period='allsafe',
        scale='100+ Lightning runs · Optuna',
        tags=('forecasting', 'deep learning'),
        stack=('PyTorch', 'pytorch-forecasting', 'Lightning', 'Optuna'),
        note='Employer code. Described, not shared.',
    ),
    Project(
        slug='llm-finetuning',
        title='LLM fine-tuning (LoRA)',
        kicker='Real LoRA fine-tuning runs of LLaMA 3 on commodity hardware.',
        summary='Supervised fine-tuning with TRL and PEFT, and a QLoRA recipe ported to '
                'the machines the company actually had.',
        problem='Could the company fine-tune an open model without a GPU cluster?',
        built='LoRA SFT runs (r = 16, all linear layers) with 4-bit evaluation, and a '
              'downscaling matrix to run the recipe on CPUs and small models.',
        result='Working adapters and logs — proof the recipe runs in-house.',
        chapter='production',
        visibility=Visibility.EMPLOYER,
        period='allsafe',
        scale='TRL SFTTrainer · PEFT · bitsandbytes',
        tags=('LLMs', 'fine-tuning'),
        stack=('PyTorch', 'TRL', 'PEFT', 'bitsandbytes'),
        note='Employer code. Honest limit: tutorial datasets, no original data or '
             'evaluation.',
    ),
    Project(
        slug='ds-platform',
        title='Data science platform & governance',
        kicker='The foundation under everything else: packages, standards, CI/CD and a data catalogue.',
        summary='Packaging templates for a private PyPI, one delivery path for every '
                'model, and governance artefacts generated from the system inventory.',
        problem='Every model was a one-off notebook, and the data-flow diagrams were '
                'out of date the week after each workshop.',
        built='Templates for notebook → package → Dockerised FastAPI → Streamlit with '
              'lint, tests, SonarQube and a gated three-stage deploy; and two generators '
              'that turn an Excel inventory into a draw.io data-flow diagram and a DCAT-3 '
              'catalogue.',
        result='Every model shipped the same way, as a monitored service; the diagram '
               'and the register can no longer drift apart.',
        chapter='production',
        visibility=Visibility.EMPLOYER,
        period='allsafe · 2022 — 2026',
        scale='Private PyPI · CI/CD templates · two governance generators',
        tags=('platform', 'governance', 'tooling'),
        stack=('PyScaffold', 'devpi', 'Docker', 'SonarQube', 'openpyxl',
               'DCAT-3 JSON-LD'),
        highlights=(
            'My reference names the reusable data-science infrastructure, the '
            'company-wide data architecture and my part in the digitalisation '
            'strategy [ref:2].',
        ),
        note='Employer code; the governance generators are the easiest to rebuild '
             'publicly with a dummy inventory.',
    ),
    Project(
        slug='bi-kpis',
        title='Board KPIs & BI',
        kicker='One source of truth for the numbers the board looked at.',
        summary='Board-KPI calculations reconciled against the Jedox BI system, and '
                'Power BI reporting with training for the departments.',
        problem='The same KPI could come out differently depending on where it was '
                'calculated.',
        built='Reconciled board KPIs against Jedox and set up reporting with defined '
              'KPIs, automation and governance.',
        result='Reports the departments were trained on and could rely on [ref:2].',
        chapter='production',
        visibility=Visibility.EMPLOYER,
        period='allsafe',
        scale='Jedox · Power BI · KPI definitions',
        tags=('BI', 'governance'),
        stack=('Python', 'SQL', 'Jedox', 'Power BI'),
        note='Employer code and data. Described, not shared.',
    ),
    Project(
        slug='machine-signals',
        title='Machine and vibration signals',
        kicker='Reading the machines: CNC cycles and vibration spectra.',
        summary='CNC drilling-head cycles analysed from machine logs, and vibration '
                'spectra checked against the DIN EN 60068-2-6 standard.',
        problem='Machine logs and vibration tests were recorded but not read.',
        built='Cycle modelling, state transitions and anomaly detection from SQLite '
              'machine logs; Welch power-spectral-density analysis for vibration tests.',
        result='Efficiency and anomaly views for production, and test results checked '
               'against the standard.',
        chapter='production',
        visibility=Visibility.EMPLOYER,
        period='allsafe',
        scale='Machine logs · Welch PSD',
        tags=('signals', 'manufacturing'),
        stack=('Python', 'SciPy', 'SQLite', 'pandas'),
        note='Employer code and data. Described, not shared.',
    ),
    Project(
        slug='mtpl-case',
        title='Insurance claims case study',
        kicker='An actuarial case study on public French motor-insurance data.',
        summary='Claim frequency modelling with exposure normalisation and an honest '
                'experiment log.',
        problem='How far do standard ML models get on a real actuarial dataset?',
        built='Exposure normalisation, log-transformed targets, random forests with '
              'grid search, and an experiment log with leakage checks.',
        result='A documented ladder of experiments, kept honest about leakage.',
        chapter='production',
        visibility=Visibility.EMPLOYER,
        period='allsafe era',
        scale='Public MTPL2 data',
        tags=('insurance', 'statistics'),
        stack=('Python', 'scikit-learn', 'pandas'),
        note='Written in the allsafe years on public data; publishable once the '
             'experiment ladder is turned into a comparison table.',
    ),
)


#: The smaller repositories, in one sentence rather than more cards.
ALSO = (
    'Also on the bench, smaller and private: marriage_coach, the same agents behind '
    'Google ADK and LangChain through one port; workshops_creator, a Turing College '
    'project that turns a topic into a validated workshop page; ReflectAI, a local '
    'diary bot with ground-truth evaluation; and habit_tracker.'
)
