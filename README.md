# Databricks GenAI Portfolio

Hands-on projects built while preparing for the **Databricks Certified Generative AI Engineer Associate** exam. Each project is a working build on Databricks (Free Edition), with notes on design choices, failures and what I learned.

## Projects

| Project | What it shows | Status |
| --- | --- | --- |
| [RAG PDF Assistant](projects/rag-pdf-assistant) | End-to-end retrieval-augmented generation: PDF extraction, chunking, Delta tables in Unity Catalog, managed embeddings with Vector Search (AI Search), grounded answers, retrieval testing and failure debugging | Complete (v1) |
| MLflow tracing, model logging and registration | Packaging the RAG chain as a model and registering it in Unity Catalog | Planned |
| Model Serving and agents | Deploying the chain, tool use, Agent Framework | Planned |
| Evaluation and governance | MLflow evaluation, guardrails, monitoring | Planned |

## Skills demonstrated

Databricks, Unity Catalog, Delta Lake, Vector Search (AI Search), Foundation Model APIs, `ai_query()`, RAG design, chunking strategies, retrieval evaluation, prompt grounding, Python, SQL, Spark.

## Repository layout

```
.
├── README.md
├── LICENSE
├── .gitignore
└── projects/
    └── rag-pdf-assistant/
        ├── README.md
        ├── notebooks/        Databricks source notebooks, run in order
        ├── docs/             Design notes and case studies
        └── data/             Source document list (files are not committed)
```

## Running a project

Each project README lists prerequisites and the run order. Notebooks are in Databricks source format (`.py`) and can be cloned into a workspace with **Git folders**.

## About

Built by **[Your Name]**. Connect: [LinkedIn](https://www.linkedin.com/in/your-profile) · [GitHub](https://github.com/your-username)

## License

MIT. See [LICENSE](LICENSE).
