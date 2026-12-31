# Independent BSD verification
This branch is a research audit of upstream openai/math, pinned to weak-BSD commit 25d68c071b4859f800ddbe07a3d51f37830104d2. Upstream and audit conclusions are separate. Nothing here claims an independently completed BSD proof.

- [Rank bounds and rational point independence](rank_bounds/PROOF_AUDIT.md)
- [Direct provider ledger](rank_bounds/DIRECT_PROVIDERS.md)
- [Exact tests](rank_bounds/exact_tests.py) and [run](rank_bounds/test_run.txt)
- [Source manifest](rank_bounds/source_manifest.json), [import frontier](rank_bounds/import_graph.json), [Join references](rank_bounds/join_declarations.json)
- [Lean diagnostic (not executed)](rank_bounds/AuditRank.lean)
- [Claim register](CLAIM_REGISTER.md)

External verifier: https://math.mit.edu/~drew/openai-bsd/ (48 checks across six challenges, repeated 24 Dec).
GLN companion: https://github.com/ModDayJob/gln-independent-verification/tree/verification
