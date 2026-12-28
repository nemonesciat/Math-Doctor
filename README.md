# Math Doctor

[Install](INSTALL.md) · [Reusable corrections experiment](TRANSFER-RESULTS.md) · [MIT license](LICENSE)

[Checking under a budget](SELECTIVE-RESULTS.md) · [Self-review trial](TRIAGE-RESULTS.md) · [Preservation](PRESERVATION.md) · [Release checklist](RELEASE.md)

**Find a counterexample. Repair the assumptions. Check the repaired claim.**

A local MCP server for checking mathematical claims. It runs without a model, a research database, TensorScript or Tensor Space. All nine tools leave the user's project unchanged. Lean uses temporary files. This is an experimental [MIT-licensed](LICENSE) project.

[Evidence and results](RESULTS.md) · [Protocol](PROTOCOL.md) · [Input schemas](tools.json) · [Safety limits](SECURITY.md)

## What has been tested?

[Conversational Qwen trial](CHAT-RESULTS.md) · [Forced-choice pilots](RESULTS.md) · [Install and verify the preview wheel](INSTALL.md)

Tool accuracy, successful calls and improved answers are different measurements. The benchmark reports them separately. Use the tools to inspect evidence before relying on a model's explanation.

## A first diagnosis

Suppose a model says that a product of two nonzero integers is positive. Try this with `math_guards`.

```json
{"claim":"x*y>0","domains":{"x":[-2,2],"y":[-2,2]},"candidates":["x>0","y>0","x<0","y<0"]}
```

The scan finds two minimal pairs of assumptions. Both positive works, and both negative works. It rejects the contradictory pair x>0 and x<0 as vacuous. The search covers just 25 integer pairs. A proof for all integers still needs the sign laws.

## Nine operations

| Tool | Mechanism | Evidence |
| --- | --- | --- |
| math_audit | Obligations for implications, equivalences and analogies, plus fixed probes | Review checklist |
| math_counterexample | Restricted Python syntax, exact fractions, finite tuple search | Witness or bounded miss |
| math_guards | Enumerate subsets of supplied assumptions | Inclusion-minimal nonvacuous repairs on a box |
| math_threshold | Last false or undefined point | Weakest nonempty lower cutoff in an interval, when one exists |
| math_symbolic | SymPy rational arithmetic | Identity on the common domain with exclusions |
| math_rank | Rational row reduction and integer Smith form | Matrix invariants |
| math_review | Match the original inputs and recompute a proposed correction | Accepted edit or retained draft with verification status |
| math_trace | Alternative proof routes and jointly required premises | Dependency status under declared evidence |
| math_lean | Restricted integer expressions translated to Lean 4 | Generated statement, compiler result and axiom report |

For example, pass `{"claim":"2*x+1>6","cutoff":3}` to math_lean for all integers x ≥ 3. Adding `"upper":16` changes the goal to a finite interval. Lean failure is inconclusive. The checker does not accept arbitrary Lean, imports, or user tactics. The human reviewer must compare the generated theorem to the intended question.

## Try a claim

Ask your agent to test whether two nonsingular integer matrices with the same determinant have identical Smith factors. Require an explicit witness and an independent calculation.

1. Call `math_audit` with `{"claim":"Equal determinants imply equal Smith factors","relation":"implication","probe":"determinant_smith"}`. This probe checks a fixed statement on small diagonal matrices. It cannot interpret arbitrary prose or additional restrictions.
2. Call `math_rank` on `{"matrix":[[1,0],[0,4]]}` and `{"matrix":[[2,0],[0,2]]}`. Both determinants are four. The first Smith factors are one and two because they equal the gcd of the entries.

Two other checks are useful in everyday work.

- `math_counterexample` with `{"claim":"x**2 > 0","domains":{"x":[-2,2]}}` finds zero. A miss covers only the defined admissible tuples tested.
- `math_symbolic` with `{"action":"equal","expression":"(x**2-1)/(x-1)","rhs":"x+1"}` confirms equality on the common domain. Keep the exclusion x ≠ 1.

## Run locally

Use Python 3.11 or newer. Create a virtual environment with `python -m venv .venv`. With that environment activated in this directory, run

```sh
python -m pip install -r requirements.txt
python -I smoke.py
```

Set the MCP host's stdio command to the absolute path of the virtual environment's Python interpreter. Pass two arguments, `-I` and the absolute path of `server.py`. For a host accepting one named server, adapt these example paths.

```json
{"math-doctor":{"command":"/path/to/.venv/bin/python","args":["-I","/path/to/Math-Doctor/server.py"]}}
```

On Windows the interpreter is under .venv/Scripts/python.exe. The host can transmit tool results to its model provider. Review host settings before handling private mathematics.


Use the pinned Lean 4.24.0 executable on PATH for proof checks. Run `python -m unittest`, `python certify.py`, `python score.py` and `python score_reversal.py` from the repository root. Run tests with assertions enabled. The recorded trials can be scored without Qwen.

## When the agent might be wrong

Bind the original inputs in the host. Let the model decide whether to request verification. Use [math_review](PRESERVATION.md) to evaluate a proposed edit on the supported quantities. If the task changes, request a new check. A retained draft can still be wrong. See [the coverage theorem](Coverage.lean) for the assumptions needed when accumulating verified answers.

[Contributing](CONTRIBUTING.md) · [Source inventory](PROVENANCE.md)

## Provenance and release status

Derived from ATG-Prover. Ben Krueger directed the research and curated the questions. OpenAI Codex developed the software, mathematical tests, experiment and documentation. Qwen was the frozen subject. No model weights, private prompts, or user configuration files are included. Read [release status](RELEASE.md) before distribution.
