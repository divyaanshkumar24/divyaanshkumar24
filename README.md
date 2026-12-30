<p align="center">
  <img src="banner.svg" alt="Divyaansh Kumar Gupta — Systems that show their work, rendered as a constellation: retrieve, route, execute, verify" width="100%">
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/divyaanshkumargupta/"><img src="https://img.shields.io/badge/LinkedIn-divyaanshkumargupta-0A66C2?logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:divyaanshkumargupta24@gmail.com"><img src="https://img.shields.io/badge/Email-divyaanshkumargupta24%40gmail.com-D14836?logo=gmail&logoColor=white" alt="Email"></a>
  <a href="https://divyaanshkumargupta.me"><img src="https://img.shields.io/badge/Portfolio-divyaanshkumargupta.me-4f9dff?logo=googlechrome&logoColor=white" alt="Portfolio"></a>
</p>

### 🔝 Featured Projects

**Agent orchestration & pipelines**

| Project | What it does |
|---|---|
| **[Regulatory Filing Intelligence Agent](https://github.com/divyaanshkumar24/Regulatory-Filing-Intelligence-Agent)** | A 3-agent RAG pipeline over real SEC filings: retrieval → grounded answer → an *independent* Claude call that checks whether the answer is actually supported by its cited source text, and flags it if not. |
| **[stagechain](https://github.com/divyaanshkumar24/stagechain)** | A generic engine for chaining and routing tasks between AI agents or plain callables — triage/routing, retries with backoff, and a structured execution trace. Zero required dependencies in the core engine. |
| **[Clearline](https://github.com/divyaanshkumar24/Clearline)** | AI-assisted call compliance auditing and coaching — a Next.js frontend and FastAPI backend (transcription, pyannote.audio diarization, LLM recommendations) combined into one pipeline that lands on a compliance/coaching report, not one opaque call. |
| **[Conductor](https://github.com/divyaanshkumar24/Dc-conductor)** | A distributed job scheduler — jobs get decomposed and bin-packed across a fleet of Docker worker nodes with a Best-Fit-Decreasing algorithm, with execution streamed back live over WebSockets. |

<p align="center">
  <a href="https://github.com/divyaanshkumar24/Regulatory-Filing-Intelligence-Agent"><img src="assets/projects/regulatory-filing-agent.svg" width="49%" alt="Regulatory Filing Intelligence Agent: animated preview"></a>
  <a href="https://github.com/divyaanshkumar24/stagechain"><img src="assets/projects/stagechain.svg" width="49%" alt="stagechain: animated preview"></a>
  <a href="https://github.com/divyaanshkumar24/Clearline"><img src="assets/projects/clearline.svg" width="49%" alt="Clearline: animated preview"></a>
  <a href="https://github.com/divyaanshkumar24/Dc-conductor"><img src="assets/projects/conductor.svg" width="49%" alt="Conductor: animated preview"></a>
</p>

**Financial systems & applied AI**

| Project | What it does |
|---|---|
| **[Event-Driven Backtesting Engine](https://github.com/divyaanshkumar24/event-driven-backtesting-engine)** | A backtesting engine where look-ahead bias is structurally impossible, not just avoided by convention — the only data-access path a strategy gets is `as_of(t)`, bound to a replay clock that raises if you ask it for the future. Walk-forward optimization with purge/embargo, and every result ships with a bias audit: Deflated Sharpe Ratio, Probability of Backtest Overfitting via CSCV, gross-vs-net cost drag, capacity. A Next.js static viewer renders the report with zero Python imports. |
| **[AI Boom Lens](https://github.com/divyaanshkumar24/ai-boom-lens)** | A local-first dashboard tracking the AI boom — funding, public-company revenue, sector employment, hardware pricing — against a macro backdrop, using only real public data (FRED, BLS, SEC EDGAR). Python pipeline exports static JSON; a Next.js dashboard reads it directly with no live backend or API calls at runtime. |
| **[SEC Filing Risk-Factor Diff Tracker](https://github.com/divyaanshkumar24/SEC-Filing-Risk-Factor-Diff-Tracker)** | Paragraph-level diff of a company's 10-K "Risk Factors" section across consecutive filings — additions and removals called out explicitly, never color alone. 35 companies, 174 filings, 346 precomputed diffs from real SEC EDGAR data. |
| **[Public Company Red-Flag Screener](https://github.com/divyaanshkumar24/Public-Company-Red-Flag-Screener)** | Screens ~82 public companies' SEC EDGAR filings against 5 deterministic, methodology-cited earnings-quality red flags (Beneish M-Score components, Sloan accruals anomaly, auditor/related-party disclosure rules), with an optional BYOK LLM explanation layer. |
| **[TradedataPipeline](https://github.com/divyaanshkumar24/TradedataPipeline)** | A synthetic securities lending/repo trade pipeline — FastAPI REST API, analytics layer, SQLAlchemy (SQLite/Postgres), Docker, CI. All data is synthetic; built to demonstrate the systems design, not real trading. |

<p align="center">
  <a href="https://github.com/divyaanshkumar24/event-driven-backtesting-engine"><img src="assets/projects/backtesting-engine.svg" width="49%" alt="Event-Driven Backtesting Engine: animated preview"></a>
  <a href="https://github.com/divyaanshkumar24/ai-boom-lens"><img src="assets/projects/ai-boom-lens.svg" width="49%" alt="AI Boom Lens: animated preview"></a>
  <a href="https://github.com/divyaanshkumar24/SEC-Filing-Risk-Factor-Diff-Tracker"><img src="assets/projects/sec-risk-diff.svg" width="49%" alt="SEC Filing Risk-Factor Diff Tracker: animated preview"></a>
  <a href="https://github.com/divyaanshkumar24/Public-Company-Red-Flag-Screener"><img src="assets/projects/red-flag-screener.svg" width="49%" alt="Public Company Red-Flag Screener: animated preview"></a>
  <a href="https://github.com/divyaanshkumar24/TradedataPipeline"><img src="assets/projects/tradedata-pipeline.svg" width="49%" alt="TradedataPipeline: animated preview"></a>
</p>

---

I build systems that make their own decisions checkable — pipelines with a trace, agents with an
independent verifier, orchestration engines that show every step instead of hiding it behind one
black-box call. That discipline shows up across everything above: a generic agent-orchestration
engine, a RAG pipeline that measures its own hallucination rate, a distributed job scheduler you
can watch execute live, and a couple of financial-systems and applied-AI projects that apply the
same idea to messier, real-world data.

**Currently exploring:**
- Multi-agent pipelines where a *second, independent* pass checks the first agent's work, instead
  of trusting one model's output at face value
- Lightweight orchestration primitives (routing, retries, structured tracing) built as reusable
  infrastructure, not one-off app glue
- Applying that same "inspectable pipeline" discipline to financial-data systems and real-time
  distributed workloads

---

Also shipped: **[Social Pal](https://github.com/divyaanshkumar24/social-autopilot)** (AI-driven relationship-intelligence dashboard), **[Cipher Studio](https://github.com/divyaanshkumar24/Cipher-Studio)** (visual tool for understanding encryption/decryption ciphers), and **[attendease](https://github.com/divyaanshkumar24/attendease)** (Next.js 14 + Supabase attendance calculator).

---

### Tech stack

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white" alt="TypeScript">
  <img src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Next.js-000000?logo=nextdotjs&logoColor=white" alt="Next.js">
  <img src="https://img.shields.io/badge/React-61DAFB?logo=react&logoColor=black" alt="React">
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/SQLAlchemy-D71F00?logo=sqlalchemy&logoColor=white" alt="SQLAlchemy">
  <img src="https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?logo=githubactions&logoColor=white" alt="GitHub Actions">
  <img src="https://img.shields.io/badge/Anthropic%20Claude-D97757?logo=anthropic&logoColor=white" alt="Anthropic Claude">
  <img src="https://img.shields.io/badge/Vector%20Search-Chroma-6A4C93" alt="Chroma vector search">
  <img src="https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white" alt="pytest">
</p>

<p align="center">
  <img src="https://www.gitskins.com/api/section/stack?username=divyaanshkumar24&theme=github-dark" width="100%" alt="Languages used across my GitHub repositories">
</p>

### Activity

<p align="center">
  <img src="https://www.gitskins.com/api/section/stats?username=divyaanshkumar24&theme=github-dark" width="100%" alt="GitHub stats for divyaanshkumar24">
</p>

<p align="center">
  <img src="https://github-readme-streak-stats.herokuapp.com/?user=divyaanshkumar24&theme=dark&hide_border=true&background=0D1117&stroke=24303C&ring=4F9DFF&fire=34D399&currStreakLabel=E6EDF3" alt="GitHub streak stats" width="48%">
</p>

<p align="center">
  <img src="assets/contribution-city.svg" width="100%" alt="Contribution city: my last year on GitHub as a night skyline, one building per day">
</p>

<p align="center">
  <sub>Reach out on <a href="https://www.linkedin.com/in/divyaanshkumargupta/">LinkedIn</a>, by <a href="mailto:divyaanshkumargupta24@gmail.com">email</a>, or through <a href="https://divyaanshkumargupta.me">divyaanshkumargupta.me</a>.</sub>
</p>
