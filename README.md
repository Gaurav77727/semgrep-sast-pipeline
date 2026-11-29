# Semgrep SAST Pipeline

Reference setup for **static application security testing (SAST)** with **[Semgrep](https://semgrep.dev)**: community rule packs plus custom, tested rules, with results published to GitHub code scanning.

> Reference implementation built for learning and portfolio purposes. Tune the rule packs and severities to your codebase before enforcing them.

## What it does

- Scans source code with the `p/default` and `p/owasp-top-ten` rule packs.
- Adds three **custom rules** (`.semgrep/custom-rules.yml`): `subprocess` with `shell=True`, weak MD5 hashing, and `eval()` calls.
- **Tests the custom rules** (`.semgrep/custom-rules.py`) so rule changes cannot silently break detection.
- **Pins GitHub Actions to commit SHAs** (Semgrep flags mutable tags such as `@v4` as a supply-chain risk).
- Fails the build on findings (`--error`) and uploads SARIF results to the **Security** tab.

## Repository layout

| Path | Purpose |
|---|---|
| `.github/workflows/semgrep.yml` | CI workflow: test rules, scan, upload SARIF |
| `.semgrep/custom-rules.yml` | Custom Semgrep rules |
| `.semgrep/custom-rules.py` | Rule tests using `ruleid` and `ok` annotations |
| `src/app.py` | Sample code that follows the secure patterns |
| `.semgrepignore` | Paths excluded from scans (rule files and rule tests) |

## Run locally

```bash
pip install semgrep

# Test the custom rules
semgrep --test .semgrep/

# Scan the code
semgrep scan --config p/default --config p/owasp-top-ten --config .semgrep/custom-rules.yml .
```

## Writing a rule

```yaml
rules:
  - id: my-rule-id
    languages: [python]
    severity: ERROR
    message: Explain the risk and how to fix it.
    pattern: dangerous_call(...)
```

Add a matching test next to the rules in `.semgrep/` with `# ruleid: my-rule-id` above code that should match and `# ok: my-rule-id` above code that should not.

## Related

- [gitleaks-secret-scanning](https://github.com/Gaurav77727/gitleaks-secret-scanning)
- [trivy-security-scanning](https://github.com/Gaurav77727/trivy-security-scanning)
- [sonarqube-quality-analysis](https://github.com/Gaurav77727/sonarqube-quality-analysis)
- [sast-quality-gate](https://github.com/Gaurav77727/sast-quality-gate)

## License

MIT
