"""Índice de contextos del gestor (artículo "JKTIC COMPANY GESTOR CONTEXTO INDEX").

Actualiza context_index.md desde Condor y lo carga al contexto (hook SessionStart).
Si Condor no responde, carga la última versión guardada. Siempre termina con código 0.

Uso: python fetch_contexts.py [article_id]
"""
from __future__ import annotations

from article_sync import SCRIPT_DIR, sync_article

if __name__ == "__main__":
    sync_article(
        env_key="CONDOR_CONTEXT_ARTICLE_ID",
        default_id="5a2fb4eb-1ffb-bdd6-964f-6b2590f129b1",
        out_file=SCRIPT_DIR / "context_index.md",
        title="Índice de contextos del gestor de JKTIC (planilla Contexto Agentes)",
    )
