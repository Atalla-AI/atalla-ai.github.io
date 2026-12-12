# Release notes

## 0.1.0a2 (prepared, not released)

- Pull request `Atalla-AI/atalla#3`: manifest verification rejects path traversal, profile output masks PII,
  the unvalidated `gpu` extra is removed, CI builds and smoke-tests the wheel and sdist.
- A manual GitHub-only pre-release workflow exists; nothing has been tagged or published.

## 0.1.0a1 (unreleased)

- SDK, CLI, local runtime, MCP server and six agent skills.
- Pipeline specification with cleaning, deduplication, redaction, splitting, RAG and
  fine-tuning preparation, manifests and reports.
- Experimental `sm_120` kernels with a CPU reference.
- Sixteen numbered notebooks: 00-08 a frozen historical molab export, 09-15 plain Python 3.13 (see Notebooks).

Known gaps: no PyPI package (GitHub only, by design), no complete GPU validation, no GPU benchmark, no hosted service.
