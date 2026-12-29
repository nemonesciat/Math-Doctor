# Math Doctor

Math Doctor is a local MCP server for checking mathematical claims. It searches for counterexamples, computes exact matrix invariants, and checks restricted integer statements in Lean.

## Install

Use Python 3.11 or newer in a virtual environment.

```sh
python -m pip install https://github.com/nemonesciat/Math-Doctor/releases/download/v0.1.0a3/math_doctor_mcp-0.1.0a3-py3-none-any.whl
```

In your MCP client, add a **stdio** server. Set the command to the full path of the installed executable and leave the arguments empty.

- Windows — `.venv\Scripts\math-doctor.exe`
- macOS and Linux — `.venv/bin/math-doctor`

Only `math_lean` requires Lean 4.24.0 on `PATH`. See [client configuration and source installation](INSTALL.md) and [security limits](SECURITY.md).

## Example

Does every integer satisfy `x² > 0`? Call `math_counterexample` with

```json
{"claim": "x**2 > 0", "domains": {"x": [-2, 2]}}
```

The tool returns `{"x": 0}` as a witness. One counterexample disproves the claim. If a search finds none, its conclusion covers only the values tested.

## Tools

| Tool | What it checks |
|---|---|
| math_counterexample | Searches a finite domain for a violating input. |
| math_guards | Finds minimal sets of supplied assumptions that make a claim hold on a finite domain with at least one admissible input. |
| math_threshold | Finds the earliest point from which a claim holds through the end of an integer interval. |
| math_symbolic | Simplifies or compares rational expressions and reports domain exclusions. |
| math_rank | Computes rational rank, kernels, determinants and integer Smith factors where defined. |
| math_review | Recomputes a proposed correction against the original inputs. A retained draft can still be wrong. |
| math_audit | Lists proof obligations and runs predefined checks for common claims. |
| math_trace | Tracks which conclusions depend on missing or refuted premises. |
| math_lean | Generates and checks a Lean statement. Compare the generated statement with the intended claim. |

[Tool schemas](tools.json) · [Contributing](CONTRIBUTING.md) · [Credits](PROVENANCE.md) · [MIT license](LICENSE)

## Research

[Transformation-guided repair](ORBIT.md) · [Task signatures](SIGNATURE.md) · [Activation steering](ESCAPE.md) · [Error recovery](BASINS.md) · [Qwen experiments](TRANSFER-RESULTS.md) · [Verification budgets](SELECTIVE-RESULTS.md) · [Preservation proofs](PRESERVATION.md)
