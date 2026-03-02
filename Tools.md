### Bandit (SAST)
- Installation: `pip install bandit`
- Command: `bandit -r [target_directory]`
- Pass/Fail Criteria: 
	- Fail if any finding has Severity: Medium (or higher) AND Confidence: High.
	- Action: Provide the line number and the specific ast replacement.

### Pip-Audit
- Command: `pip-audit`
- Protocol: Scan `requirements.txt` or `pyproject.toml` before every commit.
- Remediation: If a vulnerability is found, the agent must suggest the specific version upgrade that resolves the CVE.

