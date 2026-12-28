# Install the developer preview

The source checkout supports direct stdio use. The preview wheel is for testing installation away from the checkout. No public package registration is implied.

## Build

Use Python 3.13 in a clean virtual environment. From the source root run

```sh
python -m pip install "setuptools>=77" wheel build
python build_preview.py
python -m pip install dist/math_doctor_mcp-0.1.0a3-py3-none-any.whl
```

The builder copies eight named runtime files plus an empty initializer into a temporary build tree. It checks the wheel file list before copying the artifact to dist. Record the artifact hash when distributing a build. The archive excludes trial logs, model weights, tokens, local configuration, Git history and the experimental chat agent.

## Connect

Find the absolute path of the installed math-doctor executable in the environment's bin directory or Scripts directory on Windows. Use that executable as the stdio server command with no arguments. In a host that accepts one named server, replace the example with your own absolute path.

```json
{"math-doctor":{"command":"/absolute/path/to/.venv/bin/math-doctor","args":[]}}
```

To check the installation, ask for math_rank with matrix [[3,8],[2,5]]. Expect determinant −1. If the host reports no tools, inspect its stderr and check the interpreter location. Do not paste credentials into a report.

## Interoperability test

Ensure Lean 4.24.0 is on PATH. If using elan, select the toolchain outside the checkout as well because checks run in a temporary directory. Then run from the source root with the installed environment active.

```sh
python -m pip install "mcp==1.30.0"
python -I sdk_check.py
```

This optional test launches the installed server from a fresh directory via the official Python MCP client. It checks discovery, nine tool calls, rejection of malformed input and a final ping. The SDK is a test dependency only.

## Research replay

Run `python score_chat.py --verify` for the original agent calls and the deterministic comparison. Run `python score_adapter.py` for the exploratory formatting replay. Scoring requires no model. Run `python reproduce.py --chat --port 8080 --output rerun-chat.jsonl` only with a compatible isolated local llama.cpp server. The `--retry-format` mode uses the archived chat.jsonl as the source of the original histories, even when a new output file is supplied.

The release checklist and remaining limits are in [RELEASE.md](RELEASE.md) and [SECURITY.md](SECURITY.md).

For Pilot D run `python score_triage.py --examples --verify` offline. Run `python certify_triage.py` and `lean Preservation.lean` with Lean 4.24.0 for the independent arithmetic checks and conditional theorem. To sample new responses on a compatible isolated local server use `python reproduce.py --triage --port 8080 --output new-triage.jsonl`. The separate `--examples` option uses the archived drafts in triage.jsonl. Keep the original files intact when rerunning.
