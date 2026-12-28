# Escaping wrong answers with frozen weights

**Encouraging the model to move broke correct decisions too.** With a trusted stop on verified answers, adaptive steering increased stable recovery from 25 to 32 of 64 starting states. Without that stop, the same rule reduced stable recovery from 16 to 7. It displaced seven of nine correct starts that the original model would have kept.

## Results

Each raw run cost 10,093 prompt tokens and 68 generated tokens. All 12 repeat checks agreed with their initial calls. Each policy was evaluated on the same recorded three choices per state. Fixed policies ignore the other proposals and could run more cheaply in deployment. Majority uses the baseline on a three-way tie. Escape keeps a moving baseline proposal. If the baseline stays put, it tries the first intervention that changes the answer, alternating sign priority by question and starting index.

| Policy | Right starts kept / 16 | Wrong starts changed / 48 | Immediately repaired / 48 | Eventually stable / 64 | Stable with trusted stop / 64 | Extra redirects after stop |
|---|---:|---:|---:|---:|---:|---:|
| Baseline | 9 | 28 | 6 | 16 | 25 | 20 |
| Positive | 9 | 27 | 8 | 18 | 26 | 22 |
| Negative | 4 | 33 | 10 | 9 | 28 | 18 |
| Majority | 8 | 30 | 8 | 16 | 28 | 18 |
| Escape | 2 | 38 | 9 | 7 | 32 | 12 |

Stable means eventually reaching the correct operation and staying there. The trusted stop makes that operation absorbing, without directing wrong states toward it. It requires a reliable way of recognizing correctness. Only 9 of the 38 wrong departures under escape went directly to the correct choice. The positive condition matched baseline retention in aggregate but lost two previously stable choices and gained two others.

### Where steering runs out of options

A planner with the target and the full measured graph could reach the correct choice from at most 36 of 64 starts, including the 16 already correct. It could solve every start on only 5 of 16 tasks. The remaining 11 tasks each had a closed region that required an additional exit. Across those tasks 12 states belonged to these regions and another 16 had no route out of their influence. One new arbitrary redirect per region is sufficient in this graph model. The adaptive rule with a trusted stop required 12 redirects, one above this optimum.

On item 8, the largest Smith factor of [[15,10],[5,20]] is 250/5 = 50, operation B. Starting at A, the three runs propose A, A and C. Starting at C, they propose A, A and A. No switching schedule reaches B from either start. Even visiting a different wrong choice does not escape the pair.

### What if the host remembers rejected choices?

With a separate yes/no membership verifier and the power to try a new letter, both model-guided and cyclic elimination resolved 64/64 starts under the unique-answer promise. The model-guided order used 147 queries versus 144 for deterministic cyclic order. Their respective counts at one, two and three queries were (16,13,35) and (16,16,32). Model-guided elimination considers baseline then alternating signs, skipping rejected candidates and falling back to cyclic order. Both use the same three-query ceiling. The cyclic policy needs no model. Each verdict in this simulation comes from comparing a letter to the trusted answer key, not from reading a proof. If the host already has the target label, it can dispatch directly. The elimination comparison matters when only membership tests are available.

These are descriptive results about choosing operations. The experiments show neither a universal tradeoff nor a change to Qwen's stored knowledge.

## Methods

Pilot H tests operation selection on 16 new integer matrices. Each question requests a determinant, a largest Smith factor, a right nullity, or a sum that requires appending a zero column. Each family uses all four answer positions. Only the provisional operation changes between the four starts. On feedback we substitute the selected letter into a fresh prompt. No hidden state or transcript carries over.

We used frozen Qwen4-35B-A3B-Uncensored-AD-IQ2_XS with the existing Uncensored-Repair-LoRA on llama.cpp b13710. Context 1536, greedy one-letter grammar, seed 739. Three matched runs at baseline and with opposite signs of the same temporary unit vector (NumPy seed 917) at layer range 20..20. One fixed sign or no intervention per server. No optimization or training. See the [protocol](ESCAPE-PROTOCOL.md) and [prompts](escape.py).

The independent question count is at most 16. Repeated starts and signs on the same question do not constitute independent problems. The matrix checker and operation labels are withheld during generation. We use operation identity as the criterion because different operations can give the same number. [Concrete arithmetic certificates](EscapeChecks.lean) check determinants, Smith witnesses and minors. The mapping from language to operations remains human-specified.

## What does an intervention buy?

For a fixed question, each provisional choice x has up to three observed successors. Add an edge to each successor. The host may stop on an independently accepted solution g. The graph is a finite model of the interface. Edges describe observations, with no guarantee of the same behavior under different templates or runtime settings.

A state can be steered to g exactly when it has a path to g. If a path exists, choose a successor one step closer along a shortest path. The remaining distance is a nonnegative integer that decreases strictly at each step. In the opposite direction, the states with no path to g form a closed set. Even a policy using its full history cannot escape this set with these operations.

Contract each strongly connected component into one vertex. Count the sinks outside the accepted solution. This count is exactly the minimum number of new unit-cost redirects needed after protecting g, when any state can be pointed directly to g. Each such sink requires an exit. Adding one exit from each suffices since every component in the finite acyclic graph has a path to a sink. A model intervention that changes several edges together need not have this cost.

This uses standard graph reachability and augmentation ideas. See [Reachability and safety games](https://logic.rwth-aachen.de/files/LS-WS19/chapter1-2up.pdf) and Eswaran and Tarjan's [Augmentation Problems](https://doi.org/10.1137/0205044). We make no priority claim for the graph argument.

[escape_policy.py](escape_policy.py) implements the planner and a separate elimination procedure. The planner needs the trusted target and a measured graph. It is an oracle comparison. The elimination procedure receives only exact yes/no verdicts. A negative verdict permanently removes one candidate. With exactly one valid option promised, four candidates require at most three queries. Three are necessary in the worst case because two rejections still leave two candidates. This bound depends on asking about one candidate at a time. Uncertain verdicts must stop the procedure. The example assumes a reliable verifier for the requested operation.

## Literature

- Li et al., [Inference-Time Intervention](https://arxiv.org/abs/2306.03341), study inference-time activation shifts. Lee et al., [Conditional Activation Steering](https://arxiv.org/abs/2409.05907), study gating by conditions.
- Hedström et al., [MERA](https://arxiv.org/abs/2510.13290), optimize directions and calibrate interventions or abstention. Here we fix a random direction and switch between recorded outcomes. The pilot does not evaluate MERA.
- Goyal and Daumé, [Steering Safely or Off a Cliff?](https://arxiv.org/abs/2602.06256), motivate measuring preservation and robustness separately. Our retention measure covers only one correct starting letter per task.
- Stechly, Valmeekam and Kambhampati, [On the Self-Verification Limitations of Large Language Models](https://arxiv.org/abs/2402.08115), motivate separating internal revision from external verdicts.

## Reproduction

Run from the source checkout. Scoring requires no model. The proof commands use Lean 4.24.0.

```sh
python score_escape.py --all
python -m unittest test_escape
python basin_checks.py --escape
python certify_escape.py
lean Escape.lean
```

[Escape.lean](Escape.lean) proves the decreasing-rank and closed-set implications. [EscapeMaps.lean](EscapeMaps.lean) checks concrete policy edges, strict distance descent, and nonempty disjoint closed regions from the archive. The Python graph extraction and optimum proof are outside the kernel. The test suite compares the minimum count against exhaustive policy search on all 1,029 three-state graph/target pairs with nonempty rows. The elimination test covers all 4,096 combinations of four-state proposal functions, targets and starts.

To sample again, launch separate local servers and use reproduce.py with --port, a fresh --output and --escape 0, 1 or -1. For nonzero signs create FILE with pulse.vector(path, sign), using NumPy, and launch with --control-vector FILE --control-vector-layer-range 20 20. The sign argument records the condition. It does not reconfigure a running server. Concatenate the three JSONL outputs and pass their parsed rows to score_escape.replay. [Archived choices](escape.jsonl).
