# XSSleuth-X implementation roadmap

**Current state:** Specification, not executable scanner. Original XSSleuth++ code was not provided.

1. Implement a strict domain allowlist and reject out-of-scope redirects/IPs.
2. Implement opt-in GET and POST parameter inventory in a local test application.
3. Inject harmless unique markers and record reflection positions.
4. Parse reflection contexts (HTML body, attribute, script string, URL, JSON).
5. Add context-aware test cases with user supplied permitted payload lists.
6. Confirm findings with clear evidence; do not equate raw reflection with XSS.
7. Add WAF response indicators, bounded concurrency and throttling.
8. Emit validated JSON reports and reproducible evidence for each finding.
9. Add unit tests, CI, and a documented local intentionally vulnerable test fixture.
10. Only after implementation, document actual invocation flags and publish screenshots of real runs.
