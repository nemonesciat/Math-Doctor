# When should Qwen check its own answer?

**On 18 fresh inputs, ordinary hand review produced the most usable correct answers.** Three matched checks after demonstrations covered two correct drafts and just one of the eleven unsuccessful drafts. We have little evidence that Qwen recognized its own errors selectively.

## Paired results

Each policy started with the same seven correct drafts, eight other parsed drafts and three missing answers. A repair here includes recovering from a missing answer. The scoring contract requests a leading ANSWER label and a single integer.

| Review | Correct / 18 | Gains | Correct drafts retained / 7 | Unparsed finals | Fallback score / 18 |
|---|---:|---:|---:|---:|---:|
| Hand recomputation | 11 | 4 | 7 | 1 | 11 |
| Voluntary tool | 5 | 1 | 4 | 10 | 8 |
| Risk cues | 7 | 0 | 7 | 3 | 7 |
| Demonstrations (exploratory) | 9 | 3 | 6 | 2 | 10 |

The risk cues cleared the [primary criterion](TRIAGE-PROTOCOL.md) against voluntary checking. That apparent advantage disappears when a missing final answer defaults to the draft. All four lost scores across policies came from unparsed responses. No initially correct integer was replaced by a parsed wrong integer. The demonstration response for item 1 explicitly said KEEP. For item 4 the coached final correctly explained that the largest factor was 49 without the requested label. The frozen parser also takes the first integer of a labelled expression such as 29×20 − 17×34. The fallback column is a sensitivity analysis. None of these scores measures parameter forgetting.

Two hand-review gains repaired explicit wrong integers and two recovered unparsed drafts. In the demonstration arm only the recovered Smith answer on item 7 followed a matching tool result. The two other gains came without tool calls.

## What did the agent choose?

Voluntary and risk-cued branches each checked one unsuccessful draft and zero correct drafts on the exact input. One random check hits an unsuccessful draft with probability 11/18. The coached branch also issued one invalid formula. With examples, three of four successful calls matched the question. Randomly allocating three checks would hit 1.83 unsuccessful drafts on average. The observed count was one. This tiny sample cannot establish a reliable routing effect.

Item 5 asked for the smallest cutoff for which every integer through 23 satisfies `x % 4 != 1 or x > 15`. The last failure is 13, so the answer is 14. The agent copied an example matrix, called math_rank and returned 225. The tool computed its largest Smith factor correctly. This motivates binding the original task in the host before the model proposes any edit.

An offline [preservation rule](PRESERVATION.md) accepted only parsed proposals supported by a matching successful check. It scored 7, 7 and 8 for voluntary, coached and example branches respectively. The example branch recovered one omitted answer while preserving all seven successes. This replay allows filling an empty draft. The standalone math_review API requires two integers. An independently supplied structured input sent directly to the right tool gave 18/18. That control bypasses interpretation and tool choice entirely.

## Budget and replay

Six signed determinants, six largest Smith factors and six bounded cutoffs. One shared draft, then a review and final turn in each branch. The first three policies were order balanced. Examples were added after seeing primary behavior. All had generation ceilings of 20 + 56 + 20 per problem, or 1,728 tokens per arm, context 1,536, no retries, and at most one external call per enabled review. These are equal generation allowances. Actual generation, prompt cost and external work differ. Each row charges for the shared draft.

| Review | Prompt tokens | Generated | Turns at cap / 54 | Tool seconds |
|---|---:|---:|---:|---:|
| Hand | 7,993 | 1,513 | 38 | 0 |
| Voluntary | 8,975 | 763 | 29 | 1.02 |
| Cues | 9,707 | 542 | 16 | 1.25 |
| Examples | 14,810 | 1,315 | 32 | 2.17 |

Frozen Qwen4-35B-A3B-Uncensored-AD-IQ2_XS with existing Uncensored-Repair-LoRA, llama.cpp b13710, greedy seed 739, thinking disabled. No updates to weights. The model emitted textual decisions translated to MCP by the adapter. One run per item. No answer key in the conversation. The small caps and frequent truncation limit interpretation.

Run `python score_triage.py --examples --verify` to replay [primary](triage.jsonl) and [supplementary](examples.jsonl) calls and inspect per-case results. [Lean checks](TriageChecks.lean) cover arithmetic answers. The [general theorem](Preservation.lean) assumes a sound acceptance rule. Neither validates natural-language interpretation.

Next test the choice to verify independently of transcription. Let the agent return only KEEP or CHECK, bind each input in the host, and compare against random checking with exactly the same number of checks on unseen families.
