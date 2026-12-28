# Can Qwen repair its own answer?

**Yes on some matrix questions. No overall advantage in the original paired trial.** A follow-up recovered three blocked tool requests. Two led to new correct answers. Tool use remained concentrated in one family.

[Protocol](CHAT-PROTOCOL.md) · [Conversations](chat.jsonl) · [Exploratory replacements](retries.jsonl) · [Lean checks](ChatChecks.lean)

## Original trial and exploratory replay

Each row contains four fresh tasks. The two review branches started with exactly the same draft. These scores allow Markdown bold around the initial ANSWER label.

| Family | Draft | Hand review | Tool available | After formatting replay |
| --- | ---: | ---: | ---: | ---: |
| Signed determinant | 2 | 2 | 2 | 2 |
| Largest Smith factor | 1 | 1 | 2 | 4 |
| Minimum sufficient cutoff | 2 | 3 | 2 | 2 |
| Total out of 12 | 5 | 6 | 6 | 8 |

Both original reviews preserved all five correct drafts and repaired one different error each. The original comparison failed the positive advantage criterion. Hand review repaired a cutoff. On that same item the tool-enabled response independently derived 4 in prose but stopped without the required leading answer. It received no credit. A literal parser rejecting bold Markdown scored 0, 3 and 1 in the three original columns. That mainly measures compliance. We report both because the formatting adjustment followed observation of the first response.

## One verified correction

For the matrix with rows (45,30) and (15,35), Qwen gave 5 and kept 5 after checking by hand. In the other branch it requested math_rank with the original entries. The server returned determinant 1125 and factors 5 and 225. Qwen selected 225, the larger factor.

An independent check multiplies the matrix on the left by [[0,−1],[1,12]] and on the right by [[2,7],[−1,−3]]. Both transformations have determinant one. They produce diag(5,225). The positive entries satisfy divisibility. See matrix7 in the [Lean file](ChatChecks.lean).

## Where the agent failed

Qwen requested math_rank on all four Smith questions and never requested a tool on the other eight. Only one request conformed to the strict CALL protocol. Three had bold names and fenced JSON. The original bridge treated those as ordinary assistant text. It did not dispatch them.

The optional [adapter](chat_adapter.py) was written after seeing the failures. It strips a limited set of presentation markers. It cannot invent a call, select the operation from a question or supply missing arguments. We replayed only the three affected final turns with the same original drafts and audit messages. The model changed 12 to 60, kept 1, and changed 3 to 117. Combined with the original successful call, all four requests used the exact original inputs. All four final answers matched the corresponding tool values. A claim of improvement needs fresh tasks with the adapter frozen in advance.

The determinant errors 271 instead of 43 and 1205 instead of 25 survived hand review and tool availability. Qwen decided to check them by hand. A stronger checker cannot help an agent that skips it. A deterministic baseline using the question author's mapping to tools, with no inference, got 12/12. That mapping solves the routing problem for the baseline. It was never given to Qwen.

## Accounting

Model and adapter as in [the earlier pilot](RESULTS.md), now using the llama.cpp chat endpoint with thinking disabled, greedy decoding, seed 739, six CPU threads, 12 GPU layers and one isolated local slot. No training. Each branch had a 1,536-token context ceiling per call and 48 + 80 + 64 output tokens per item. Qwen wrote the draft, selected an optional tool or reviewed by hand, then wrote a final answer. Text calls were relayed over actual MCP stdio. The model did not use provider-native function calling. Feedback entered the conversation as a user message. No answer key or correctness label entered a model prompt.

| Branch | Input tokens | Output tokens | Successful external calls |
| --- | ---: | ---: | ---: |
| Hand review | 6,805 | 2,251 | 0 |
| Original tool review | 7,884 | 2,181 | 1 |
| Reconstructed tool review | 8,110 | 2,181 | 4 |

These are matched ceilings, not equal total compute. Each row charges the shared draft. The original trial used 60 unique chat calls. Three exploratory reruns consumed 1,238 additional input and 192 output tokens. The original tool took 2.54 seconds and the three replay calls took 2.36 seconds combined. Length limits were frequent, affecting 32/36 hand and 28/36 original tool turns including shared drafts. We assessed the labelled integer only. Justifications can be incomplete or wrong. Twelve related tasks do not support a general accuracy claim.

## Recheck

Run `python score_chat.py --verify`, `python score_chat.py --strict`, `python score_adapter.py` and `python certify_chat.py` from the source directory. Lean 4.24.0 accepted 16 concrete checks without axiom dependencies. Four determinant calculations, four two-sided integer diagonalizations and four pairs of cutoff sufficiency and boundary failure checks support the keys. The parser, interpretation of the questions and Qwen's written proofs were not formalized.

Next test a frozen adapter on held-out families with longer explanations. Compare voluntary checks against a policy requiring evidence on uncertain answers. Keep correct drafts protected and measure unnecessary interventions.
