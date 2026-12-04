# Execution record — version 0.1.0

Prepared 4 December 2026. AI-assisted implementation and execution in the session's local container. No real cryptographic operations or external services were used.

- Source repository snapshot SHA-256: `bc26be87715f637b6b72717e5b8a4919787432352649216715dc5dc59e651a02` (Global-Post-Quantum-Security-Research-main(1).zip; public-facing candidate, still private).
- Runtime: CPython 3.13.5, Linux x86_64.
- Commands: `python -B -m unittest -v`; `python -B demonstrator.py --output RESULTS.json`; repeated execution to a separate file and `cmp`.
- Repeat comparison: byte-identical JSON output. Input fingerprints are embedded in RESULTS.json.
- No third-party packages imported. Only this runtime/environment tested; compatibility on other environments remains to be reproduced.
- Scope: author-designed regression and synthetic comparison only. No independent review or independent replication performed. No maintenance or participant time measured.

## Test log (repeat run)

```text
test_cycle_rejected (test_demonstrator.DemonstratorTests.test_cycle_rejected) ... ok
test_dangling_edge_rejected (test_demonstrator.DemonstratorTests.test_dangling_edge_rejected) ... ok
test_deterministic (test_demonstrator.DemonstratorTests.test_deterministic) ... ok
test_duplicate_change_rejected (test_demonstrator.DemonstratorTests.test_duplicate_change_rejected) ... ok
test_graph_transitive (test_demonstrator.DemonstratorTests.test_graph_transitive) ... ok
test_hold_with_review_reason (test_demonstrator.DemonstratorTests.test_hold_with_review_reason) ... ok
test_invalid_change_rejected (test_demonstrator.DemonstratorTests.test_invalid_change_rejected) ... ok
test_known_failure_preserved (test_demonstrator.DemonstratorTests.test_known_failure_preserved) ... ok
test_missing_provenance (test_demonstrator.DemonstratorTests.test_missing_provenance) ... ok
test_missing_reference_rejected (test_demonstrator.DemonstratorTests.test_missing_reference_rejected) ... ok
test_reference_separation_and_immutability (test_demonstrator.DemonstratorTests.test_reference_separation_and_immutability) ... ok
test_scope_incomplete (test_demonstrator.DemonstratorTests.test_scope_incomplete) ... ok
test_unknown_node (test_demonstrator.DemonstratorTests.test_unknown_node) ... ok
test_unrelated (test_demonstrator.DemonstratorTests.test_unrelated) ... ok

----------------------------------------------------------------------
Ran 14 tests in 0.004s

OK
```

The manifest verifies file content integrity but is not a digital signature, identity attestation or source authenticity proof.
