# Math Doctor · 0.1.0a2 preview

Proposed standalone repository: `nemonesciat/Math-Doctor`. Local release candidate for review. The MCP transport is stdio. No public endpoint or automatic updater.

## Verified locally on Windows

An isolated Python 3.13 installation of the private wheel passed discovery, nine successful tool calls, malformed input rejection and a final ping with the official Python MCP SDK 1.30.0. The SDK test is separate from the chat trial. The wheel excludes all experiments and carries the Private :: Do Not Upload classifier. See [installation and replay](INSTALL.md).

The local Windows release pass also exercised 21 unit tests, oversized-message recovery, offline replay of the archived trials including [Pilot E](SELECTIVE-RESULTS.md), Lean certificate generation and the coverage theorem. The [source inventory](PROVENANCE.md) identifies runtime and research material. The current private wheel contains the same nine operations as the previous preview.

## Review checklist

- Rebuild in an isolated environment using requirements.txt. Run the unit tests, stdio smoke test, certificate generator and all score scripts.
- Confirm that the logs contain only synthetic prompts, model responses, tool results and measurements. No user files, GGUFs, tokens, local machine paths or ATG databases belong in a release.
- Review the proposed MIT license in LICENSE.proposed and the origin of the extracted workers before activating it. SymPy, Lean and model weights are separate dependencies.
- Exercise an independent MCP client on Linux and a native host. The checked-in workflow is proposed CI and has not yet run on GitHub. Test timeouts, worker cleanup and memory limits before use with untrusted clients.
- Keep claims narrow. The host can preserve correct answers under stated assumptions. These trials provide no reliable advantage for model-selected checks over random allocation.
- After maintainer approval, activate the chosen license, create the repository and push main. Check CI before tagging a preview.

The earlier Math Core snapshot remains independent. The nine public-facing names use the math_ prefix to avoid collisions with ATG-Prover.
