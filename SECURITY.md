# Trust boundary

Run this preview locally with trusted inputs and a trusted Python and Lean installation. Do not expose it as a network service. The stdio server has no network tool. The optional benchmark client connects only to a user-specified localhost port.

The arithmetic worker parses a restricted expression grammar. Lean receives generated integer formulas and fixed tactics in a temporary directory. The server rejects request lines over 64 KiB and limits worker time. It is not an OS sandbox. CPU, memory and process descendants need stronger containment before accepting adversarial input. Use a restricted account or container. Keep untrusted checkouts off PATH. Hosts may forward results to model providers.

Please report security concerns privately to the maintainer. Never include credentials, model weights or private prompts in an issue.
