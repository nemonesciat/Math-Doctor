# Does checking more answers always help?

**A host can preserve correct answers while accumulating verified corrections on a fixed workload. Qwen's decisions gave no clear advantage over random checking.** The host must keep the original questions and the successful answers. No training occurred.

## Matched verification budgets

The format-constrained follow-up used the [same 24 questions](selective.py) as the initial format trial. Each policy starts with the same seven correct answers. Scores are counts out of 24. The first four checks are a prefix of the eight.

| Priority rule | 4 checks | 8 checks | Retained / 7 | Tool seconds at 8 |
|---|---:|---:|---:|---:|
| Random, seed 211 | 10 | 13 | 7 | 9.21 |
| Qwen chooses CHECK first | **11** | 13 | 7 | 10.49 |
| Independent answers disagree | 10 | 12 | 7 | 8.38 |
| Sum of both signals | 9 | 13 | 7 | 9.53 |
| Uniform random expectation | 9.83 | 12.67 | 7 | — |
| Perfect error localization ceiling | 11 | 15 | 7 | — |

With b checks, random sampling without replacement repairs 17b/24 errors in expectation. Only five answers received CHECK. Four were wrong. Thirteen of nineteen KEEP decisions were wrong too. The choice trajectory was 7, 8, 9, 10, 11, 11, 11, 12, 13. Slots six through eight were allocated among KEEP by shuffled tie-break. Averaging over ties, choice scores 7 + 4×4/5 = 10.2 after four and 11 + 3×13/19 ≈ 13.05 after eight. One successful ordering at four is weak evidence.

### Independent answers can share a mistake

The second independent sample scored 4/24, fixing one and losing four correct answers. The samples disagreed on 11 items, seven of which were first-draft errors. Ten of 13 agreements were wrong. Both samples gave 36 for the largest Smith factor of diag(3,12). The determinant is 36 and the largest Smith factor is 12. Repeated agreement cannot substitute for checking the quantity.

### Transfer

Six problems per family. First samples scored 2 signed determinants, 1 largest Smith factor, 1 bounded cutoff and 3 right nullities. The last family was new to this trial series. At eight checks the choice policy scored 4, 5, 1 and 3 respectively. Combined routing scored 3, 4, 2 and 4. The host knows which operation to apply and calculates right nullity as columns minus rational rank. An extra correct nullity reflects host computation. Transfer of model skill remains unestablished.

## What is guaranteed?

[Coverage.lean](Coverage.lean) models a fixed operation that returns an answer to the original question or abstains. Each returned answer must satisfy the correctness predicate. Under that assumption, a final answer is correct exactly when the initial draft was correct or some selected operation answered. Adding operations preserves every success even if reordered. Covering all initially incorrect drafts is necessary and sufficient for complete recovery. Lean 4.24.0 checked exact, monotone and complete_iff_cover with propext, Classical.choice and Quot.sound.

For a finite service catalogue, assign each sound operation the set of questions it answers. Minimum cost for guaranteed recovery of a known error set is weighted set cover when costs add and coverage is fixed. This elementary reduction does not tell us where unknown errors are. Here one check treats one question, so even perfect targeting needs 17 checks. With arbitrary unknown errors, guaranteeing all 24 by these checks alone needs 24. Two operation types suffice in the supplied menu, math_rank and math_threshold, and both are needed under this dispatch. No minimum over all possible algorithms is implied.

The host installed exact computed answers, even when neither sample proposed them. A gate limited to choosing between these two samples could recover at most 8/24. The result depends on retention, stable questions and sound results. Replacing old answers with fresh guesses, changing task distributions or comparing unrelated equal-size check sets has no such guarantee.

## Reproducibility and limitations

[Protocol](SELECTIVE-PROTOCOL.md) and [scorer](score_selective.py). Frozen Qwen4-35B-A3B-Uncensored-AD-IQ2_XS and existing Uncensored-Repair-LoRA on llama.cpp b13710. Temperature 0.55, thinking disabled, context 1,536. Each run has 72 model calls. All four policies reuse identical inference and are charged the same 16 + 16 + 8 token ceilings per question. Checks are replayed from [24 host-bound MCP calls](bound.jsonl) with independent arithmetic checks using minors, gcds and finite enumeration. The unrestricted host control got 24/24. Tool times sum recorded call durations. Policies were evaluated offline and received no labels or check results while routing.

- [Initial unrestricted text](selective.jsonl) used 5,696 prompt and 773 output tokens. Strict parsing missed 23 first answers and 19 second answers. Scores were 0 and 2. All policies scored 4 and 8 under their respective checking budgets. With no recorded successes this trial cannot test preservation. Unparsed responses include correct integers followed by prose.
- [Grammar follow-up](constrained.jsonl) used 5,374 prompt and 188 output tokens. All responses parsed. We added the grammar after seeing the first run's format failure. It changes generation. The follow-up reuses questions and is exploratory. No comparison across runs estimates learning.

Run `python score_selective.py --verify` and `python score_selective.py --constrained`. Use `lean Coverage.lean` separately. The theorem does not certify the parser, Python implementation or translation of prose into structured operations. For new samples use reproduce.py with --selective or --constrained, --port and a fresh --output path, then pass the new rows to score_selective.score using score_selective.read. The latter mode requires llama.cpp grammar support.
