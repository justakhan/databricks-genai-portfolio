# Databricks notebook source
# MAGIC %md
# MAGIC # 05. Retrieval evaluation (hit rate@k)
# MAGIC A fixed set of questions with known source documents, and one number to compare after every change.
# MAGIC
# MAGIC Limitation: this checks the source file, not the exact chunk, over a small collection. Treat it as a method demonstration. A stronger test uses more questions and checks the chunk that contains the answer.

# COMMAND ----------

INDEX = "workspace.genai_cert.doc_chunks_index"


def retrieve(question, k=3):
    q = question.replace("'", "''")
    return spark.sql(f"""
        SELECT source, chunk_index, text FROM vector_search(
            index => '{INDEX}', query_text => '{q}', num_results => {k})
    """).collect()

# COMMAND ----------

EXAM = "Databricks-Certified-Generative-AI-Engineer-Associate-Exam-Guide-Mar26.pdf"
PAPER = "2005.11401v4.pdf"
PREP = "ai-prep-guide-any-databricks-certification.pdf"

tests = [
    ("What objectives are in Section 2: Data Preparation?", EXAM),
    ("What topics are in Section 4: Assembling and Deploying Applications?", EXAM),
    ("What is retrieval-augmented generation?", PAPER),
    ("What does the DPR retriever do?", PAPER),
    ("How should I use an AI chatbot to study for a Databricks exam?", PREP),
]

hits = 0
for q, expected in tests:
    sources = [r.source for r in retrieve(q, 3)]
    ok = expected in sources
    hits += ok
    print(ok, q)

print("hit rate@3:", hits / len(tests))
