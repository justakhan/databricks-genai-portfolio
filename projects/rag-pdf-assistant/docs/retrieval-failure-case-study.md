# Case study: when a RAG app answers "I do not know"

## Symptom

The question "What domains are on the Databricks GenAI exam and what are their weights?" returned: the provided context does not include the domains or their weightings.

## Principle

The LLM only sees the chunks retrieval gives it. If the right chunk is not retrieved, or does not exist, the model has nothing to answer from. Debug retrieval before changing the model or the prompt.

## Investigation

| Check | Finding |
| --- | --- |
| Retrieve with `k=8` instead of 3 | All eight results were opening chunks of two documents (titles, purpose, courses). Raising top-k did not help, so top-k alone was not the cause. The question's words matched the introductions best: retrieval matched the topic, not the specific fact. |
| Read the exam outline chunks in full | Chunks 4 to 8 contained the full outline (six sections and their objectives), with clean text. |
| Count percent signs in chunks 3 to 8 | Zero in every chunk. |

## Root cause

The domain weights were not in the PDF text. The weights come from the exam's web page, which was not in the document set. The model's refusal was correct.

I first suspected a ranking problem. The percent-sign count showed that was wrong: always verify the hypothesis against the data before tuning.

## Fix

Add the missing source (the exam web page saved as a PDF), re-run extraction and chunking, and sync the index.

## Common causes of retrieval failure

| Cause | What it looks like | Typical fix |
| --- | --- | --- |
| Answer missing from the corpus | Model declines, no chunk contains the fact | Add the source and re-ingest |
| Top-k too small | The right chunk ranks below the cutoff | Raise k, then re-rank |
| Wording mismatch | Question and document use different vocabulary | Hybrid search, query rewriting, better embedding model |
| Broken extraction | Headings separated from numbers, scrambled tables, ligature symbols | Better extraction, cleaning, OCR |
| Bad chunk boundaries | A heading ends one chunk and its content starts the next | Structure-aware chunking, more overlap |
| Chunks too big or too small | Diluted meaning, or no context | Tune size, parent-child chunking |
| Competing similar documents | Near-duplicates crowd out the best chunk | Metadata filters, cleaner corpus, re-ranking |
| Weak embedding model | Poor domain, language or length fit | Change model and rebuild the index |
| Stale index | Table changed but index was not synced | Sync, or continuous sync |
| Vague or multi-part question | Needs facts from several places | Query rewriting, sub-questions |

## Measuring instead of guessing

A fixed set of questions with known answers gives a number (hit rate@k, precision@k, MRR) to compare before and after each change. See `notebooks/05_retrieval_evaluation.py`.

## Takeaways

1. A wrong answer can mean the information is missing from the corpus. Check that first.
2. Chunking and extraction quality set the ceiling for answer quality.
3. Evaluate retrieval and generation separately: relevance asks whether the right chunks came back, groundedness asks whether the answer is supported by them.
4. Delta Sync indexes need Change Data Feed on the source table and a sync after the table changes.
