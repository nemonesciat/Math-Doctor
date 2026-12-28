# Math Doctor 0.1.0a3

[Public source](https://github.com/nemonesciat/Math-Doctor) · [MIT](LICENSE) · [Installation](INSTALL.md) · [Provenance](PROVENANCE.md)

This is an experimental local stdio MCP server. No hosted endpoint, automatic updater or PyPI registration is required. The source includes synthetic mathematical experiments and responses. The wheel contains only the nine-tool runtime and package metadata including the license.

## Verification

On Windows with Python 3.13, the isolated installation passed the official MCP SDK 1.30.0 client test for discovery, nine calls, malformed input rejection and a final ping. The test suite covers arithmetic, review, routing, evidence portability and oversized-message recovery. See the repository Actions tab for hosted checks. The checked arithmetic in [Pilot F](TRANSFER-RESULTS.md) is distinct from performance of the reasoning model.

## Limits

Use with trusted local clients. See [security guidance](SECURITY.md) for limits of worker isolation. Review client settings before handling private material. Pilot results describe a particular frozen setup. Rerun with new inputs and menu permutations before relying on a measured gain.
