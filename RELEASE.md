# Math Doctor · 0.1.0 preview

Proposed standalone repository: `nemonesciat/Math-Doctor`. Local release candidate for review. The MCP transport is stdio. No public endpoint or automatic updater.

## Review checklist

- Rebuild in an isolated environment using requirements.txt. Run the unit tests, stdio smoke test, certificate generator and both score scripts.
- Confirm that the two benchmark logs contain synthetic prompts only. No user files, GGUFs, tokens, local machine paths or ATG databases belong in a release.
- Review the proposed MIT license in LICENSE.proposed and the origin of the extracted workers before activating it. SymPy, Lean and model weights are separate dependencies.
- Exercise a real MCP client on Linux and Windows. The checked-in workflow is proposed CI and has not yet run on GitHub. Test timeouts, worker cleanup and memory limits before use with untrusted clients.
- Keep claims narrow. The pilot demonstrates a functioning checker and a failure of assisted forced-choice inference.
- After maintainer approval, activate the chosen license, create the repository and push main. Check CI before tagging a preview.

The earlier Math Core snapshot remains independent. The eight public-facing names use the math_ prefix to avoid collisions with ATG-Prover.
