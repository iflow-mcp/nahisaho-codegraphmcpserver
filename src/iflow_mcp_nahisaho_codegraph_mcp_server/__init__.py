"""
CodeGraph MCP Server

A Model Context Protocol server for code graph analysis with GraphRAG capabilities.
Provides semantic code understanding through AST parsing, graph-based analysis,
and community detection.

Architecture: Library-First (ADR-001)
"""

from iflow_mcp_nahisaho_codegraph_mcp_server.config import Config


__version__ = "0.8.0"
__author__ = "CodeGraph Team"

__all__ = [
    "Config",
    "__version__",
]
