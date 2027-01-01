# Publication security and privacy

These guides share transferable engineering methods, dated measurements and selected configuration parameters. They do not establish that the workstation is hardened or safe to expose on the Internet.

| Release classification | Policy |
|---|---|
| Public-ready after owner review | Hardware models, historical performance, sanitized device-independent settings, synthetic fixtures, verified aggregates, public upstream references |
| Review before publication | Historical software versions; screenshots, logs, source fingerprints, private repository names, exact service bindings, topology and workflow details |
| Never publish | Credentials/tokens, private keys, cookies, identities, serials, hostnames, real network addresses, DNS/firewall/router rules, remote endpoints, account IDs, private prompts/manuscripts/media, voice reference audio, complete proprietary runtime or executable privilege policy |

Use synthetic inputs; retain originals privately. Fingerprints support traceability but should not be used to infer private contents. Do not distribute model weights, commercial assets, fonts, or voices without redistribution and consent checks.

## Operational safeguards

- Local API examples should use placeholders or loopback. Do not expose an unauthenticated inference or automation endpoint. Remote access is a separate authenticated, encrypted, least-privilege deployment.
- Agent instructions are not authorization boundaries. Enforce read/write permissions outside the model; obtain approval for external writes and paid requests. Keep secrets out of prompts, logs, tool arguments and Git. Use scoped credentials stored outside source control.
- Keep dependencies and drivers current; use vendor-supported configurations. Do not publish details of unpatched security weaknesses or bypass controls.
- Before a public release scan **all commits and branches**, source, media/OCR, PDF annotations/metadata, archive contents, and generated logs. No scan proves absence of every secret. If a secret was committed, revoke/rotate first; cleaning the latest tree alone does not remove history.

## Sources (reviewed Dec 31, 2026)

- [GitHub: leaked secret remediation](https://docs.github.com/en/code-security/tutorials/remediate-leaked-secrets/remediating-a-leaked-secret)
- [GitHub: secret scanning detection scope](https://docs.github.com/en/code-security/reference/secret-security/secret-scanning-scope)
- [OWASP: sensitive information disclosure](https://genai.owasp.org/llm2026/llm022026-sensitive-information-disclosure/)
- [OWASP: system prompt leakage](https://genai.owasp.org/llmrisk/llm072025-system-prompt-leakage/)
- [OWASP: agent tool misuse and exploitation](https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/)
