# Does a verified failure improve Qwen's next decision?

**No measurable gain in these two single-token pilots.** The checker computed the correct repair on every supported case. This says little about free-form reasoning or autonomous tool use. Neither was tested.

## Pilot A · smallest sufficient lower bound

Which of four thresholds makes a predicate true from there through 16, while keeping the threshold as small as possible? All predicates are over integers in 0 through 16. An external harness supplied the last failing input to the evidence arm. It did not supply the answer number.

| Family | Neutral | General hint | Last failure | Exact scan alone |
| --- | ---: | ---: | ---: | ---: |
| Linear | 3/8 | 2/8 | 3/8 | 8/8 |
| Quadratic | 2/8 | 2/8 | 2/8 | 8/8 |
| Remainder | 1/8 | 2/8 | 0/8 | 8/8 |
| All | 6/24 | 6/24 | 5/24 | 24/24 |

The evidence arm gained two, lost three, preserved three correct answers and left 16 incorrect. It failed the retention rule. The paired two-sided sign test on five changes gives p = 1. With a small templated sample this does not establish equivalence. The advice arm picked option 1 on all 24 questions. Each label was correct six times.

Each arm used 1,802 input tokens and 24 one-token decisions. Each diagnostic scan evaluated 17 integers, 408 evaluations in total. The checker alone can solve the task by returning the first integer after the last failure. The tool column is a deterministic comparison using the same scans. It consumes no model tokens.

[Recorded predictions](pilot.jsonl) · [Scorer](score.py) · [48 Lean checks](Pilot.lean)

Lean 4.24.0 checked each proposed interval and a counterexample at the preceding integer. Any smaller threshold includes that same counterexample. The generated statements use finite enumeration and reported no axiom dependencies. The translator, correspondence to the English prompts and scoring code are outside those Lean statements.

## Pilot B · do the decisions survive relabeling?

After observing the position bias we generated 12 more cases from related templates. We asked whether a proposed bound sufficed, reversing which digit meant yes on a second presentation. The 24 calls per arm represent only 12 paired questions.

| Condition | Correct calls | Correct both ways | Wrong both ways | Changed semantic answer |
| --- | ---: | ---: | ---: | ---: |
| Neutral | 12/24 | 1/12 | 1/12 | 10/12 |
| Last failure | 12/24 | 0/12 | 0/12 | 12/12 |

The neutral arm selected 1 on 22 calls. The evidence arm selected 1 on all 24. The deterministic check agreed with the generated truth on 12/12 questions. No reliance on a model to translate the result into an option number was required.

Each arm used 1,648 input tokens and 24 one-token decisions. The evidence calculation scans 17 integers per question, with one result shared across both answer mappings. These are matched inference budgets, not equal amounts of external computation.

[Recorded predictions](reversed.jsonl) · [Scorer](score_reversal.py) · [Protocol](PROTOCOL.md)

## Reproducibility and interpretation

Frozen local Qwen4-35B-A3B-Uncensored-AD-IQ2_XS GGUF, existing Uncensored-Repair-LoRA, llama.cpp backend b13710, CPU only, six threads, single slot, context 512. These names identify the local artifacts. We did not verify upstream weight provenance or distribute weights. No optimization, new training, chat history or retrieval. Raw completion prompts, no chat template. A common positive digit bias and temperature one yield the candidate probabilities. We score the highest probability, not the sampled token. Period padding equalizes lengths and may affect predictions. Control and intervention differ in both wording and information.

Run `python score.py` and `python score_reversal.py` to replay the scores. With a separately launched compatible local llama.cpp server on port 8080, use `python reproduce.py --port 8080 --output rerun-a.jsonl` and add `--reversal` with a different output filename for B. The client requires the tokenize and completion endpoints. Different tokenizers or runtime versions may invalidate matching. The archived records include gold labels and reports for scoring. Only the prompt field was sent as model text.

**Design decision.** Preserve independently checked results in structured form. Ask the agent to explain a witness and validate the explanation before accepting it. Next compare native chat tool use against chat-only reasoning with equal decoding allowances, held-out families and an abstention option. A one-token decoder is a poor proxy for a complete mathematical agent.
