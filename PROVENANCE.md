# Source and evidence inventory

Ben Krueger directed the research. OpenAI Codex developed the implementation, experiments and proofs. Qwen generated experimental outputs. No endorsement by a model provider is implied.

| Material | Origin and scope |
|---|---|
| exact.py, audit.py, server.py, tools.json | Adapted from the project's ATG-Prover and Math Core work. Names and schemas in this repository are authoritative. |
| reason.py, diagnose.py, verify.py, review.py | Local Python checks and restricted Lean generation. No dependency on the private ATG database or its server. |
| Lean files | Generated arithmetic checks and standalone conditional theorems. Typechecking these files does not establish correctness of the Python implementation. |
| JSONL files | Synthetic mathematical trials, public-test inputs, generated answers, tool records and timings. The source distribution includes these research records. The wheel omits them. |
| External software | Python and SymPy for runtime, Lean for proof checking, Python MCP SDK for integration tests. Model weights, adapters, llama.cpp and third-party packages are supplied separately. |

## Releasing a snapshot

Review the tracked files, including model outputs, before distribution. Package the reviewed tree rather than copying a development directory. The wheel builder uses a runtime allowlist. Record both archive hashes and the source commit. Review the license for the selected distribution and any externally contributed changes. Keep client configurations, private conversations, tokens and model binaries outside the repository.
