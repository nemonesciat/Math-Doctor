# Pilot D · selective verification

Freeze the text adapter, execution bridge and Markdown-tolerant answer parser at 91ad0b1. Eighteen new inputs, six per familiar family, including easy checks. No scored example used for tuning. Every question has a single shared draft. Protect every correct draft, regardless of difficulty. All six branch orderings occur three times each. Same frozen Qwen and existing adapter, greedy chat, 1,536 context limit, 20/56/20 generated tokens per branch, no retries, at most one tool call per enabled branch. Prompt lengths and actual generation vary. Charge each arm for its shared draft. Record external computation separately.

Compare hand review, voluntary verification and risk-cued verification. Primary success requires more correct final answers than voluntary verification with zero lost correct drafts. Discrimination means a higher exact-input tool call rate on incorrect than on correct drafts. Measure gain, loss, retention, omissions, correct routing, unnecessary checks, calls and actual token use. No correctness feedback to the model. A rise in checking alone is not evidence of improved discrimination. No training or persistent learning is claimed.

Offline comparators: deterministic tool with hand-translated inputs, and a preservation gate that accepts an edit only if a successful call on exactly the requested object independently supports the proposed answer. Otherwise retain the draft. Report these separately from model accuracy. Compare successful-call enrichment to random allocation of the same count across the 18 items. Exploratory small-sample evidence only.

## Exploratory follow-up

After observing some primary responses, add one example-guided branch to the same frozen drafts. Three call demonstrations and one KEEP example replace the decision instruction. The examples use other questions. Keep the same generation limits and account for the extra prompt tokens. This is a follow-up on the same items and cannot serve as independent replication.
