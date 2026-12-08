# Databricks notebook source
# MAGIC %md
# MAGIC # 01. Setup
# MAGIC Creates the Unity Catalog schema and Volume used by the project.
# MAGIC
# MAGIC Objects are addressed as `catalog.schema.object`. Free Edition's default catalog is usually `workspace`.

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT current_catalog();

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS workspace.genai_cert;
# MAGIC CREATE VOLUME IF NOT EXISTS workspace.genai_cert.docs;

# COMMAND ----------

# MAGIC %md
# MAGIC Next: upload the PDFs listed in `data/README.md` to the Volume (Catalog, then the Volume, then Upload to this volume).
# MAGIC Files will be available under `/Volumes/workspace/genai_cert/docs/`.
