# When does an answer survive correction?

A correct answer can be easy to keep and hard to recover. In a frozen Qwen pilot, adding two relevant arithmetic rules increased the number of preserved correct choices from 10 to 12 of 16. It reduced the number of questions where all four starting choices reached and stayed at the correct one from five to three.

## Experimental unit

Each question has four possible operations. Each prompt includes a provisional letter and asks the model to keep or revise it. Greedy decoding gives a four-entry transition table. Feedback replaces just the provisional letter. This defines a finite dynamical system outside the model. A model with a growing transcript or persistent internal activations would define a different system.

We measured 16 fresh matrix questions, four each on Smith factors, right nullity, a composite sum and signed determinants. The correct letter rotates through A–D within each family. Each condition used 9,576 prompt tokens and 68 one-token decisions, including four repeated checks. All eight repeats agreed. A wrong operation with a coincidentally correct numerical answer counts as wrong. Both arms use the same isolated Qwen4-35B-A3B-Uncensored-AD-IQ2_XS and pre-existing Uncensored-Repair-LoRA, llama.cpp b13710, seed 739, context 1536, explicit prompt and restricted greedy decoding. No fitting or weight updates.

| Measure | General advice | Arithmetic rules |
|---|---:|---:|
| Preserve correct start | 10/16 | 12/16 |
| Correct a wrong start immediately | 20/48 | 14/48 |
| Eventually reach and stay correct | 28/64 | 24/64 |
| All four starts converge correctly | 5/16 | 3/16 |
| All four starts converge to one wrong choice | 1/16 | 0/16 |
| Questions containing a cycle of length > 1 | 4/16 | 5/16 |
| Minimum total transition edits for global correctness | 16 | 23 |

The 64 starts share 16 questions. They are not independent observations. These are descriptive results. The rule card and advice differ in wording and content. Labels remain a confound. For example, the advice arm selected D only three times out of 64.

### A sharp example

Item 7 asks for the signed determinant of [[8,7],[9,6]]. The result is −15 and the corresponding operation is D. Under advice all four starts produce C, a globally attracting error. With the card each start returns itself. The correct choice survives but no wrong choice improves. The second system needs three transition edits to force convergence to D. The first needs only two.

## Minimum external repair

For a deterministic function f on a finite set and trusted target g, let b be the number of cycles disjoint from g. If any individual transition can be redirected at unit cost, the minimum number of edits for global attraction to g is

    b + 1[f(g) differs from g].

Every disjoint cycle requires one changed edge or it traps its own starts forever. The edge at g must separately be a self-loop. For sufficiency, point a single edge from each disjoint cycle directly to g and fix g. Every orbit previously entered one of the cycles, so every orbit now reaches g. This is an elementary functional graph argument. It assumes a known target and arbitrary edge changes. It gives no method for inferring the right answer or for realizing an edge change inside a neural network.

[repair_map.py](repair_map.py) constructs a minimum edit list. [Tests](test_basins.py) compare against brute-force search for every four-state function and target, 1,024 pairs. Run from the source checkout.

```python
from repair_map import diagnose
result = diagnose([2, 2, 2, 2], target=3)
assert result["edits"] == [2, 3]
assert result["patched"] == [2, 2, 3, 3]
```

## Final-token representations

We separately encoded all 128 prompt states with unpooled embeddings and unit-normalized the last 2,048-component vector of each prompt. We stored [pairwise distances](distances.jsonl). For an observed transition from x to y, subtract the distance of x from a fixed reference prompt from the distance of y from that same reference. Re-encoding the selected letter supplies the second vector. No hidden state passes between prompts.

| Mean Euclidean change | Advice | Rules |
|---|---:|---:|
| Toward correct-start reference, all other starts | −0.241 | −0.165 |
| Toward a false reference, averaged over the three | −0.089 | −0.090 |
| Wrong-to-different-wrong transitions relative to correct reference | +0.016 | +0.019 |
| Mean separation of pairs, before → after | 0.567 → 0.324 | 0.584 → 0.355 |

The last-token vectors encode a provisional letter, with no guarantee that the model endorses it. Any transition landing exactly on the reference reduces its distance to zero by construction. In a post-hoc check excluding landings and unchanged states, only 8 of 18 wrong-to-different-wrong transitions moved closer in each arm. A narrowing distribution alone cannot establish a latent pull toward mathematical truth.

## Related work

Huang, Geng and Kolter train systems for solution-dependent stability in [Equilibrium Reasoners](https://arxiv.org/abs/2605.21488). Fein-Ashley and Rashidinejad use an explicit learned fixed-point module in [Solve the Loop](https://arxiv.org/abs/2605.12466). Blayney and colleagues study layer-dependent recurrences in [looped models](https://arxiv.org/abs/2604.11791). These studies motivate testing which state is actually iterated. Our feedback state is a letter. [Huang and colleagues](https://arxiv.org/abs/2310.01798) report failures of unaided self-correction. [Todd and colleagues](https://arxiv.org/abs/2310.15213) investigate causal interventions on task representations. Those experiments motivate stronger controls than similarity alone.

## External memory and composition

[basin_checks.py](basin_checks.py) compares earlier Pilot E errors to candidate quantities. On items 1 and 17, predicted Smith factors matched absolute determinants. On item 7 a predicted right nullity matched left nullity. Coincidence generates a diagnostic hypothesis only. The code enables prewritten checks for the flagged quantities, includes a determinant check and composes the Smith and nullity routines for the zero-column question. Given the right task labels, the host matched independent calculations on 16/16. [Lean](BasinChecks.lean) checked concrete determinant, diagonalization and minor witnesses. The general interpretation of minors, the router and the extraction procedure remain outside those proofs. The replay uses trusted labels. The fixed rules supplied to Qwen came from the previous pilot. No autonomous theorem discovery is claimed.

## Layer 20 perturbation

After scoring the behavioral trial, we ran an exploratory control-vector experiment. At the correct provisional letter, compare an uncached baseline with the two signs of a single random unit direction applied at llama.cpp layer range 20..20. The intervention lasts one model call. The subsequent trajectory comes from the original finite map, without the perturbation. No new information about the correct choice enters the map. All 32 uncached baseline decisions reproduced the corresponding choices.

| Starting from a stable correct choice | Advice | Rules |
|---|---:|---:|
| Perturbed trials across two signs | 20 | 24 |
| Dislodged | 7 | 4 |
| Returned after dislodgement | 4 | 1 |
| Still lost after replay | 3 | 3 |

The rules resisted more perturbations in this sample, yet each arm ended with three unrecovered trials. The subsets of stable items differ. The two signs are correlated, and there was only one perturbation direction. Across both arms 33 of 44 stable-start trials resisted the pulse, five recovered through discrete feedback and six remained lost. A correct latent attractor would require a defined hidden-state update and recovery across a neighborhood of internal states. These observations do not establish one. A useful next control is to compare matched starts across multiple independent directions and label permutations.

## Reproduce

Run from the repository root with Python dependencies installed. All scoring uses the saved records. Only the last command needs Lean 4.24.0.

```sh
python score_basins.py --all
python score_pulse.py
python -m unittest test_basins
python basin_checks.py
```

[Protocol](BASINS-PROTOCOL.md) · [Transitions](basins.jsonl) · [Pairwise distances](distances.jsonl) · [Pulse records](pulses.jsonl)

For fresh inference, supply a compatible isolated local llama.cpp server, --port and a new --output path to reproduce.py. Use --basins for generation, --geometry for a separate embedding server with --embedding --pooling none --embd-normalize -1, and --pulse 0 for a baseline generation server. For --pulse 1 or --pulse -1, first generate the matching vector file with pulse.vector(path, sign) using NumPy, then start the generation server with --control-vector FILE --control-vector-layer-range 20 20. The sign option only labels the request records. Configure the server separately. Geometry and pulse modes read the archived baseline prompts. Model weights, control files and full embedding arrays are excluded.
