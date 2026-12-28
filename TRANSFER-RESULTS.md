# Can an external correction help on a new question?

**In this pilot Qwen used a rule card more effectively when choosing a calculation than when producing an integer itself.** With the same program menu, prompts matched in length and identical generation budgets, the card scored 17/24 against 9/24 with general advice. One of those 17 numerical successes came from a wrong operation returning the same number. This is evidence about a frozen model using external memory. The experiment did not train the model or demonstrate persistent recall without the card.

## From a mistake to a reusable operation

[The earlier trial](SELECTIVE-RESULTS.md) found an answer of 36 for the largest Smith factor of diag(3,12). That is the determinant. The two positive invariant factors of a nonsingular integer 2 by 2 matrix multiply to the absolute determinant, and the first is the gcd of the entries. Therefore divide the absolute determinant by that gcd. The second rule uses rank-nullity. The right kernel dimension is the column count minus rational rank, so adding a zero column increases it by one.

For example the fresh matrix [[2,6],[4,2]] has determinant −20 and gcd 2. The largest factor is 10. Appending a zero column gives right nullity 1, so the composite answer is 11. In the program condition Qwen chose among four predefined operations, including this composition. The host bound the original matrix and supplied exact arithmetic. Qwen did not write the composite program. The researcher supplied the rules after observing earlier errors.

## Frozen Qwen on 24 fresh items

Each family has six items. Gains and losses are paired against the plain response.

| Condition | Smith | Nullity | Composite | Determinant | Total | Gains / losses | Prompt / generated tokens |
|---|---:|---:|---:|---:|---:|---:|---:|
| Plain integer | 1 | 3 | 1 | 1 | 6 | 0 / 0 | 1353 / 61 |
| General advice | 2 | 3 | 0 | 0 | 5 | 3 / 4 | 2307 / 61 |
| Correction card | 1 | 2 | 1 | 0 | 4 | 2 / 4 | 2475 / 60 |
| Menu only | 1 | 4 | 2 | 3 | 10 | 7 / 3 | 2331 / 48 |
| Menu and length-matched advice | 3 | 1 | 1 | 4 | 9 | 7 / 4 | 3459 / 48 |
| Menu and correction card | 4 | 6 | 3 | 4 | 17 | 12 / 1 | 3459 / 48 |
| Host knows operation | 6 | 6 | 6 | 6 | 24 | 18 / 0 | No model |

The three program conditions chose the intended operation 10, 8 and 16 times respectively. Relative to menu alone the card kept all ten numerical successes and gained seven. Relative to matched advice it gained eleven and lost three. Direct integer generation did worse with the card. Strong letter preferences persisted despite rotating the menu. The card chose A/B/C/D 12/6/5/1 times, matched advice 0/2/11/11. One seed per item and six instances per family leave open whether the intervention survives new labels, prompt paraphrases and different mathematical domains. The matched control uses period padding, which may itself affect selection.

### Retention and coverage

An exploratory offline replay kept the plain answer whenever the selected operation differed from the trusted task label. It repaired eleven, retained all six and finished at 17. This replay combines two model responses and privileged metadata, so it is outside the single-response comparison. Supplied with the intended operation, the host could already solve all items. Enumeration found all four menu entries necessary to recover those eleven fixes with the recorded selections held fixed. All share one underlying MCP operation, math_rank. This is a minimum for a restricted menu, with no claim about minimum program size.

### What sort of convergence?

Under a sound retained correction, the set of remaining errors changes from E to E minus the covered set. Repeating exactly the same coverage is idempotent. If each round covers at least a fraction p of the remaining errors, the residual count after t rounds is bounded by (1−p)^t times its initial value. The coverage floor is an additional assumption. This experiment measures no activations or repeated latent updates.

## Replay

[Protocol](TRANSFER-PROTOCOL.md) · [Sampler and rules](transfer.py) · [Scorer](score_transfer.py) · [Lean arithmetic witnesses](TransferChecks.lean)

The isolated Qwen4-35B-A3B-Uncensored-AD-IQ2_XS model used its existing Uncensored-Repair-LoRA and llama.cpp b13710, temperature 0.55, context 1536, seeds 8000 + item index and thinking disabled. Six conditions × 24 questions = 144 fresh calls. Each used one independent response capped at eight tokens with a grammar. Per item all program conditions reused the same [recorded matrix calculation](transfer-checks.jsonl), about 30.18 seconds for all 24. Direct responses were scored without tool feedback. Matching actual inference tokens applies only to the two matched program conditions.

Run these from the source directory with dependencies installed.

```sh
python score_transfer.py --verify
python score_transfer.py --menu-only
python score_transfer.py --length-control
python certify_transfer.py
```

The scorer checks against separate arithmetic using gcd, determinants and minors. Lean checks 24 concrete statements covering determinants, unimodular diagonalizations and rank-minor witnesses. The general Smith and rank criteria, translation and Python code are outside these concrete proofs. Use reproduce.py with --transfer, --menu-only or --length-control on a compatible local server with --port and a new --output path. The length control also requires the tokenize endpoint.
