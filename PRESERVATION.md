# Should the agent change its answer?

Suppose the draft is 60 for the largest Smith factor of a matrix. The agent finds the determinant 240 and proposes replacing 60 by 240. The determinant is right. The edit is wrong.

## Try math_review

```json
{
  "quantity": "smith",
  "original": {"matrix": [[16, 12], [28, 36]]},
  "draft": 60,
  "proposal": 240,
  "tool": "math_rank",
  "arguments": {"matrix": [[16, 12], [28, 36]]}
}
```

The result selects 60, reports retained, and marks the selected answer verified. The first Smith factor is 4. The product of the two factors is 240. The second factor is 60.

- Change the draft to 12 and the proposal to 60. The result accepts the correction.
- Change one matrix entry in arguments. The result keeps the draft and reports unmatched. No verification is claimed.
- Set the draft to 12 and the proposal to 240 with matching inputs. Neither answer is right. The draft stays unverified. A host should display that uncertainty or abstain.

## Integration boundary

The host must preserve the requested quantity and original inputs **before** asking the model to make a revision. It should record the actual operation and arguments independently. A model that controls both copies could change both at once. Comparing copies cannot authenticate them.

Supported quantities are det (integer determinant), smith (largest nonzero integer Smith factor) and threshold (smallest nonempty cutoff in the supplied finite interval). The last requires original and arguments to contain claim, lower and upper. Matching is strict on JSON values, including the spelling of formulas. The tool recomputes the result. It never trusts an answer the model attributes to another tool. On a tool error the host should retain the draft as unverified.

## Why this rule works

Let a verifier decide whether to accept a proposed answer. Accept it if the verifier approves and otherwise keep the draft. If the verifier is sound, the resulting answer is correct exactly when the draft was correct or the proposal was approved.

Conversely, suppose each question admits a correct draft and the rule preserves every correct draft against every proposal. Pick a correct draft for a particular question. Any proposal that wins approval replaces it, so that proposal must be correct. Thus preservation forces soundness.

[Preservation.lean](Preservation.lean) proves both directions and includes a wrong-question counterexample. This is a conditional theorem about a rule. It does not verify the Python implementation, its input binding, or the model's underlying knowledge. The rule may keep a wrong draft forever. Detecting and repairing errors is a separate measurement.
