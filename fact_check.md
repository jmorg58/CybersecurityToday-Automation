# Fact Verification Prompt

Review the proposed Cybersecurity Today script against the provided source data.

Flag:
- Unsupported claims
- Incorrect dates
- Incorrect CVE identifiers
- Overstated severity
- Speculation presented as fact
- Vendor marketing language
- Missing attribution
- Ambiguous or unverifiable threat actor claims

Output:
- PASS, PASS_WITH_WARNINGS, or FAIL
- List of required corrections
- List of optional improvements
- High-risk claims that must be removed before publishing
