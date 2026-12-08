# Databricks notebook source
# MAGIC %md
# MAGIC # 02. Extract and chunk
# MAGIC Reads text from each PDF, cuts it into overlapping chunks, and saves a Delta table.
# MAGIC
# MAGIC Why chunk: models read a limited amount of text, search is more precise on small pieces, and less text costs less.

# COMMAND ----------

# MAGIC %pip install pypdf

# COMMAND ----------

dbutils.library.restartPython()

# COMMAND ----------

import os
from pypdf import PdfReader

CATALOG = "workspace"
SCHEMA = "genai_cert"
VOLUME_PATH = f"/Volumes/{CATALOG}/{SCHEMA}/docs/"
TABLE = f"{CATALOG}.{SCHEMA}.doc_chunks"

# COMMAND ----------

# Extract text from every PDF in the Volume.
# `or ""` guards against pages with no extractable text (for example scanned images).
docs = []
for name in os.listdir(VOLUME_PATH):
    if name.lower().endswith(".pdf"):
        reader = PdfReader(VOLUME_PATH + name)
        text = "\n".join((p.extract_text() or "") for p in reader.pages)
        docs.append((name, text))

print([(n, len(t)) for n, t in docs])

# COMMAND ----------

def chunk(text, size=1000, overlap=150):
    """Fixed-size character chunks. Each chunk starts `size - overlap` after the previous one."""
    out, start = [], 0
    while start < len(text):
        out.append(text[start:start + size])
        start += size - overlap
    return out

rows = []
for name, text in docs:
    for i, c in enumerate(chunk(text)):
        rows.append((f"{name}-{i}", name, i, c))

df = spark.createDataFrame(rows, ["chunk_id", "source", "chunk_index", "text"])
df.write.mode("overwrite").saveAsTable(TABLE)

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Change Data Feed lets a Delta Sync index see which rows changed.
# MAGIC ALTER TABLE workspace.genai_cert.doc_chunks SET TBLPROPERTIES (delta.enableChangeDataFeed = true);

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT source, count(*) AS chunks FROM workspace.genai_cert.doc_chunks GROUP BY source;
