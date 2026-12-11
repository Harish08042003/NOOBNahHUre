# Technology Decisions

| Technology | Version | License | Decision |
| --- | --- | --- | --- |
| Next.js | 16.5.1 | MIT | Current patched App Router framework for the responsive interface. |
| React | 19.1.1 | MIT | Stable UI runtime supported by the selected Next.js release. |
| TypeScript | 5.8.3 | Apache-2.0 | Static typing for frontend contracts and build-time validation. |
| Vitest | 3.1.4 | MIT | Focused frontend unit testing. |
| FastAPI | 0.115.12 | MIT | Typed asynchronous API with automatic OpenAPI documentation. |
| Pydantic | via FastAPI/settings | MIT | Request validation and structured output schemas. |
| SQLAlchemy | 2.0.41 | MIT | Portable relational persistence with PostgreSQL and SQLite support. |
| Alembic | 1.16.1 | MIT | Versioned database migrations. |
| PostgreSQL | 17 | PostgreSQL License | Production relational database. |
| SQLite | bundled | Public domain | Zero-configuration local development database. |
| Docker | current | Apache-2.0 | Reproducible local and cloud runtime packaging. |
| GitHub Actions | current | service terms | Build, test, and deployment automation. |

## Deferred integrations

The following capabilities require model selection, licensed datasets, and validated pipelines before they can be claimed:

- Game-specific YOLO detection and training.
- PaddleOCR or another OCR stack.
- Whisper transcription.
- Multimodal LLM analysis.
- LangGraph agent orchestration and RAG.
- Celery/Redis durable job processing.
- Supabase Auth/Storage or an equivalent identity and object-storage provider.
- PUBG: Battlegrounds official telemetry.
- PDF, Excel, and CSV report generation.
- Accuracy benchmarking against an annotated dataset.

These integrations are intentionally not mocked as working features.
