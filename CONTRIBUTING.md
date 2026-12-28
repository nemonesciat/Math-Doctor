# Contributing a mathematical check

Start with the smallest example that separates two plausible answers. Give the domain, quantifiers, input, proposed conclusion and independent reason for accepting or rejecting it. A correct computation on a changed input is an especially valuable regression test.

For example, on the integer diagonal matrix with entries 2 and 8, the largest Smith factor is 8 and the determinant is 16. Test both requests, a swapped quantity, and a proposed edit using a different matrix. A rejected change must leave the caller's original draft intact. Report whether that retained draft has actually been checked.

## Before proposing a tool

- Give a complete JSON example, bounded inputs, expected result, failure behavior and a case just outside the supported domain.
- Keep computation local. Avoid executing client code, opening supplied paths or fetching network resources. Document dependencies and isolation limits in [SECURITY.md](SECURITY.md).
- Update tools.json, worker dispatch, build manifest, smoke and SDK checks. Run the [installation checks](INSTALL.md) from a clean directory.
- Distinguish a witness, a finite search, a symbolic calculation and a proof. State exactly which implication a Lean file establishes.

## Reporting an agent failure

Supply a synthetic input, server version, minimal tool request and response, expected behavior and how you checked it. Remove private prompts, account details, local paths and credentials. For performance claims, include all failures, prompt and generation costs, and a comparable unaided baseline. Keep examples used to design the method separate from evaluation cases.
