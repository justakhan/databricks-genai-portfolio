# Databricks notebook source
# MAGIC %md
# MAGIC # 03. Index and retrieve
# MAGIC
# MAGIC ## Create the index (UI steps)
# MAGIC 1. Compute, then AI Search (called Vector Search in older workspaces). Create an endpoint named `genai-vs`. Free Edition allows one.
# MAGIC 2. Catalog, open `workspace.genai_cert.doc_chunks`, then Create, then the index option.
# MAGIC 3. Settings: name `doc_chunks_index`, primary key `chunk_id`, embedding source column `text`, compute embeddings on, sync mode Triggered, endpoint `genai-vs`, and an embedding model from the list.
# MAGIC 4. Wait until the index shows ready and the indexed row count equals the table's row count.
# MAGIC
# MAGIC Embeddings turn text into numbers that capture meaning. Questions must be embedded by the same model as the chunks.

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM vector_search(
# MAGIC   index => 'workspace.genai_cert.doc_chunks_index',
# MAGIC   query_text => 'What is retrieval-augmented generation?',
# MAGIC   num_results => 3
# MAGIC );

# COMMAND ----------

# MAGIC %md
# MAGIC ## Inspect the index
# MAGIC Check `ready`, `indexed_row_count`, the embedding model, and the index type.

# COMMAND ----------

from databricks.sdk import WorkspaceClient

w = WorkspaceClient()
index = w.vector_search_indexes.get_index(index_name="workspace.genai_cert.doc_chunks_index")
print(index.status)
print(index.delta_sync_index_spec.embedding_source_columns)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Read the results
# MAGIC - Scores are relative: compare them only within one query.
# MAGIC - Top-k always returns k results, even if fewer are relevant.
# MAGIC - Always read the retrieved chunks when an answer looks wrong.
