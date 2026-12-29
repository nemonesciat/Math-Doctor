# Correcting a numerical answer through related questions

[Design](ORBIT-PROTOCOL.md) · [Inputs](orbit_items.json) · [Sampler](orbit_trial.py) · [Repair rules](orbit_rules.py) · [Scores](score_orbit.py) · [Lean](Orbit.lean)

**One supported repair, no evidence of a general accuracy advantage.** The gate corrected item 13 and retained three correct original answers. It tied untreated three-view voting and every constant digit on accuracy. The untreated model gave three incorrect readings on 20 of 28 items. No policy here is recommended for deployment.

## Frozen Qwen pilot

Local Qwen4-35B-A3B-Uncensored-AD-IQ2_XS with the existing Uncensored-Repair-LoRA on llama.cpp b13710. No training or new weights. One digit, greedy constrained decoding, empty thinking block. This tests immediate numerical answers. It does not measure multi-step reasoning. Each of four arms used the same 3,872 prompt tokens, 88 generated tokens and four repeated calls. All 16 repeats matched. Total 352 decisions on 28 items. Each operation has each correct digit once, enforced during construction, so a constant scores exactly four. The sample is small and deliberately balanced.

| Offline rule | Det | Perm | Sum | Squares | Total / 28 | Gained | Lost |
|---|---:|---:|---:|---:|---:|---:|---:|
| Untreated original | 2 | 0 | 1 | 0 | 3 | 0 | 0 |
| Raw vote across 12 | 2 | 0 | 0 | 0 | 2 | 0 | 1 |
| Normalized vote across 12 | 1 | 0 | 2 | 0 | 3 | 1 | 1 |
| Untreated normalized majority | 2 | 1 | 1 | 0 | 4 | 1 | 0 |
| Contrast normalized majority | 2 | 1 | 0 | 1 | 4 | 2 | 1 |
| Random 917 normalized majority | 1 | 0 | 1 | 0 | 2 | 0 | 1 |
| Random 918 normalized majority | 1 | 0 | 0 | 1 | 2 | 1 | 2 |
| Original and swap with intervention support | 2 | 1 | 0 | 0 | 3 | 1 | 1 |
| Three views with intervention support | 2 | 1 | 1 | 0 | 4 | 1 | 0 |
| Always zero | 1 | 1 | 1 | 1 | 4 | 3 | 2 |
| Direct symbolic evaluator | 7 | 7 | 7 | 7 | 28 | 25 | 0 |

All model policies were scored on the same collected record. They can discard readings. Standalone costs differ. A direct call uses one reading, ordinary normalized majority three, the two-view support rule five, the main gate six and pooled votes twelve. Raw voting deliberately ignores that answers change with the inputs. The more relevant control is untreated normalized majority. The deterministic evaluator uses the defining formulas with matrix access, zero neural calls and also serves as the scorer. Its row is a construction check. No one used a feedback loop to retrain Qwen.

**Where did the evidence go?** Among untreated triples, two had one wrong answer, six had two, and twenty had three. The one-error theorem applies to only two items. On four items both transformed estimates agreed against the original. The gate blocked three wrong-to-wrong changes and admitted the sole repair. On only three of the 25 original misses did any intervened original supply the correct digit. The untreated original never predicted 4 or 6. Run the scorer for full digit distributions and paired IDs.

- Item 13, permanent of [[0,2],[1,0]]. Raw answers (0,2,1) decode to (0,2,2). The contrast also gave 2 on the original, so the gate corrected 0 to 2. Majority alone made the same repair.
- Item 22, permanent of [[4,6],[2,3]]. Raw answers (2,2,1) decode to (2,2,2). The true answer is 24 modulo seven, or 3. Even unanimous consistency failed.
- Item 11, sum of [[0,0],[3,4]]. Raw (0,1,1) decodes to (0,1,4). The two-view rule accepted 1 with intervention support. The third reading vetoed this loss.

## Replay

Run `python score_orbit.py`, `python -m unittest test_orbit` and `lean Orbit.lean` in the checkout. Records contain arm, zero-based item, view, digit, input tokens and repeat flag. [Plain](orbit_plain.jsonl) · [Contrast](orbit_contrast.jsonl) · [Random 917](orbit_r917.jsonl) · [Random 918](orbit_r918.jsonl).

For fresh measurements use the [Pilot I contrast procedure](SIGNATURE.md#replay) or the archived direction if locally available. Pilot J reused that direction without fresh calibration. Use `orbit_trial.vector(path, arm, contrast)` for each non-plain arm and an isolated server with `--control-vector FILE --control-vector-layer-range 20 20`. Run `orbit_trial.run(req, arm, new_path)` with a request callable accepting endpoint and JSON payload and returning decoded JSON. The plain server takes no vector. The two random draws and one contrast are samples, insufficient to infer an optimal intervention dimension.

## What information does the controller get?

The controller knows the operation and its transformation laws. It sees only the operation ID and proposed answers. It never sees the entries of the test matrix or a reference answer. The separate sampler has the matrix and the scorer can evaluate it exactly. This division models a restricted observer. On these small problems a direct calculation is simpler.

We use matrices over the integers modulo seven. For each operation ask Qwen about the original matrix M, the matrix MJ with columns swapped, and 2M reduced entrywise. Read all answers as residues. The following table is a small program for predicting how the answer should change.

| Operation | Original | Swap | Double |
|---|---:|---:|---:|
| Determinant ad − bc | y | −y | 4y |
| Permanent ad + bc | y | y | 4y |
| Entry sum | y | y | 2y |
| Sum of entry squares | y | y | 4y |

Every multiplier is invertible. For instance, a determinant triple (3,4,5) pulls back to (3,3,3) since −4 and 2 × 5 are both 3 modulo seven. One can check this without evaluating any determinant. The [law compiler](orbit_rules.py) converts degree and swap sign into the three inverse multipliers. This is a standalone Python implementation. There is no new MCP endpoint.

## What is minimal?

**Assume the only evidence consists of transported readings, any of seven answers is possible, and at most one reading is arbitrary.** Two observations suffice to detect a disagreement. They cannot always correct it. For readings (0,1), either value can be true with one corrupted position. Three suffice by majority. This is the length-three repetition code after a coordinate change. It counts readings including the original. It says nothing about minimum neural dimension.

More generally for a finite family of possible worlds and a fixed list of probes, take the minimum Hamming distance between response words of worlds requiring different answers. Exact recovery with up to t arbitrary errors is possible iff this distance exceeds 2t. The forward obstruction follows by splitting the differing positions into two groups of at most t and constructing a received word within t of both. Conversely every compatible world within t has the same answer by the triangle inequality. If two different targets have identical response words no decoder works even without noise. This is the classical distance argument applied only across distinct target classes. The proof assumes fixed probes and counts corrupted coordinates, irrespective of their dependence.

**Preservation with a gate.** Let a,b,c be the normalized untreated answers. Require b = c and an intervened original agreeing with b before replacing a. If a and at least one of b,c are correct, the gate preserves a. If both b,c are correct, a wrong original is repaired exactly when an intervention supplies the correct answer. The gate can miss a repair that plain majority makes. When both transformed estimates are wrong it can also destroy a correct answer.

[Orbit.lean](Orbit.lean) checks majority sufficiency, the two-reading impossibility, gate preservation and supported repair after normalization. It assumes the reading hypotheses. [Python tests](test_orbit.py) enumerate the response laws for all 2,401 matrices and four operations, and test all single-error positions and values. Neither check establishes an error bound on Qwen.

### A wrong concept can pass every test

Take M = diag(1,3). Its permanent is 3 and its sum of squares is 10, also 3 modulo seven. Both functions have the same scaling degree and swap sign. Every composition of swaps and nonzero global scalings keeps them indistinguishable at this M. Negate the first row instead. The permanent becomes 4 and the sum of squares remains 3. One additional kind of probe resolves this particular ambiguity. Repeating the original transformations arbitrarily often cannot.

## Literature and scope

- [Metamorphic fault tolerance](https://ieeexplore.ieee.org/document/10574423/) studies use of relations when an output oracle is unavailable. [Zhou et al.](https://arxiv.org/abs/2605.23965) study logic-grounded metamorphic tests for language models.
- [Chen, Dobriban and Lee](https://arxiv.org/abs/1907.10905) analyze group-based data augmentation. Here answers may change under the group and must be brought back to common coordinates before voting.
- [Wang et al.](https://arxiv.org/abs/2203.11171) aggregate reasoning paths. [Weng et al.](https://arxiv.org/abs/2212.09561) use backward verification. [Toh et al.](https://arxiv.org/abs/2410.12608) use program-based checks. [Huang et al.](https://arxiv.org/abs/2310.01798) document failures of intrinsic self-correction. Our controller uses external algebra and no reasoning traces.
- The distance criterion is elementary coding theory. See [Hill, A First Course in Coding Theory](https://sites.math.rutgers.edu/~zeilberg/akherim/RHcoding.pdf). We claim no priority for the coding or metamorphic principles. The contribution here is a reproducible comparison with matched activation interventions and measured retention.
