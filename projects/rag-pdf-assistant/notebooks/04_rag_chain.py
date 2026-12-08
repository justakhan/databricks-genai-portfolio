# Databricks notebook source
# MAGIC %md
# MAGIC # 04. RAG chain
# MAGIC Retrieve relevant chunks, augment the prompt, generate an answer from a hosted model.
# MAGIC
# MAGIC Set `LLM_ENDPOINT` to a chat model endpoint available in your workspace (AI Gateway lists hosted models).

# COMMAND ----------

LLM_ENDPOINT = "<your-chat-model-endpoint>"
INDEX = "workspace.genai_cert.doc_chunks_index"

# COMMAND ----------

def retrieve(question, k=3):
    """Return the top-k chunks for a question."""
    q = question.replace("'", "''")
    return spark.sql(f"""
        SELECT source, chunk_index, text FROM vector_search(
            index => '{INDEX}', query_text => '{q}', num_results => {k})
    """).collect()


def build_prompt(question, rows):
    """Augment: place labeled chunks and the question in a grounded prompt."""
    context = "\n\n".join(f"[{r.source} #{r.chunk_index}] {r.text}" for r in rows)
    return f"""Answer the question using only the context below.
If the answer is not in the context, say you do not know.

Context:
{context}

Question: {question}"""


def generate(prompt):
    """Generate: call the hosted LLM with ai_query."""
    return spark.sql(
        f"SELECT ai_query('{LLM_ENDPOINT}', :p) AS answer", args={"p": prompt}
    ).first().answer


def ask(question, k=3):
    rows = retrieve(question, k)
    answer = generate(build_prompt(question, rows))
    return {"answer": answer, "sources": sorted({r.source for r in rows})}

# COMMAND ----------

# An in-scope question: the answer should come from the paper.
print(ask("What is retrieval-augmented generation?"))

# COMMAND ----------

# An out-of-scope question: the grounding instruction should make the model decline.
print(ask("What is the capital of France?"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## When an answer is wrong
# MAGIC Call `retrieve` alone and read the chunks first. If the answer is missing from the documents, add the source. If the right chunk is present but ranked low, look at top-k, hybrid search and re-ranking. See `docs/retrieval-failure-case-study.md`.
