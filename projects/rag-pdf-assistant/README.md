# RAG PDF Assistant on Databricks

A question-answering app over PDF documents. It retrieves the most relevant passages with Databricks Vector Search (AI Search) and asks a hosted LLM to answer using only those passages.

## Why this project

LLMs do not know private or recent documents. Retrieval-augmented generation (RAG) fixes that by finding relevant text first and giving it to the model with the question. This project builds that pipeline end to end on Databricks Free Edition and documents the failures encountered along the way.

## Architecture

```mermaid
flowchart LR
    A[PDFs in a UC Volume] --> B[Extract text<br/>pypdf]
    B --> C[Chunk<br/>1000 chars, 150 overlap]
    C --> D[(Delta table<br/>doc_chunks<br/>Change Data Feed on)]
    D --> E[Vector Search index<br/>managed embeddings, hybrid]
    Q[User question] --> R[Retrieve top-k chunks]
    E --> R
    R --> P[Grounded prompt]
    P --> L[Hosted LLM via ai_query]
    L --> ANS[Answer + sources]
```

## Tech stack

| Layer | Choice |
| --- | --- |
| Platform | Databricks Free Edition (serverless) |
| Governance and storage | Unity Catalog, Volumes, Delta Lake |
| Extraction | `pypdf` |
| Embeddings and search | Vector Search (AI Search), Delta Sync index, managed embeddings, hybrid index |
| LLM | Databricks-hosted foundation model through `ai_query()` |
| Language | Python and SQL |

## Notebooks (run in order)

| Notebook | Purpose |
| --- | --- |
| `01_setup.py` | Create the schema and Volume |
| `02_extract_and_chunk.py` | Extract PDF text, chunk it, save a Delta table with Change Data Feed |
| `03_index_and_retrieve.py` | Create the index (UI steps) and query it |
| `04_rag_chain.py` | Retrieve, augment the prompt, generate, with grounding tests |
| `05_retrieval_evaluation.py` | A small hit-rate@k retrieval test |

## Setup

1. Create a [Databricks Free Edition](https://www.databricks.com/learn/free-edition) workspace.
2. Add this repository as a **Git folder** (Workspace, Create, Git folder).
3. Download the source PDFs listed in [`data/README.md`](data/README.md) and upload them to the Volume created in `01_setup.py`.
4. Set `LLM_ENDPOINT` at the top of notebooks 04 to a chat model endpoint available in your workspace.
5. Run the notebooks in order.

## Results

- 3 PDFs produced 112 chunks; the index embedded all 112 rows.
- A grounded prompt made the model decline out-of-scope questions instead of guessing.
- A five-question retrieval test returned the expected source in the top 3 every time (hit rate@3 = 1.0). This is a small, easy test: it checks the source file, not the exact chunk, over only three documents. Treat it as a method demonstration, not a benchmark.

## Case study: a failed question

The app answered "I do not know" to a question about exam domain weights. Investigation showed the weights were not in the PDF text at all, so refusing was correct. The full debugging path and the general causes of retrieval failure are in [`docs/retrieval-failure-case-study.md`](docs/retrieval-failure-case-study.md).

## Limitations and next steps

- Chunking is fixed-size by characters; a structure-aware splitter would keep sections together.
- Extracted text keeps PDF artifacts (ligature characters, line-break hyphens) that should be cleaned before chunking.
- No re-ranking or hybrid tuning yet.
- Not yet logged with MLflow, registered in Unity Catalog or served.

Planned: MLflow tracing, model logging and registration, Model Serving, and MLflow evaluation.

## Attribution

Source documents are the property of their owners and are not redistributed here. See [`data/README.md`](data/README.md).
