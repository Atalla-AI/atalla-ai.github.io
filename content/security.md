# Security

- File access is confined to the workspace; traversal and symlink escapes are refused.
- SQL is restricted to one `SELECT` with external access disabled.
- The local runtime binds to `127.0.0.1`, needs a per-session token and checks Host
  and Origin.
- **PII detection is pattern matching** for e-mail, phone, US SSN, payment cards, IPv4
  and common API-key shapes. It misses names and addresses and **does not anonymize**.

Atalla is alpha software and has had no independent security audit. Report
vulnerabilities through GitHub's private reporting on the affected repository, or ask
for a private channel in an issue without details.
