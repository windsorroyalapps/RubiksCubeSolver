# Asymptotic God's Number Bounds for n×n×n (n > 3)

Exact integer God's number g(n) is known only for n=2 (11 HTM) and n=3 (20 HTM). For n≥4 it remains open due to |G(n)| ~ exp(Θ(n²)).

## Known results
- Lower bound: Ω(n² / log n) from counting argument (Demaine et al., arXiv:1106.5736). Explicit ~12.88 n² / lg n for the leading constant.
- Upper bound: O(n² / log n) via parallel batching of commuting cubie classes.
- Explicit practical upper: **14.75 n² / lg n + o(n² / lg n)** (arXiv:2611.11018v2, Dec 2026). Within factor ~1.15 of lower for large n. Linear time, O(√N lg N) extra space. Tightest known explicit constant (prior 30.5, then ~10^40 implicit).
- Community 4×4 OBTM: upper 54 (verified Jul 2026 AnanasClassic, public GitHub artifact); 53 / BT 51 claim (Nov 6 2026 manuscript by Jiwon Byun) unverified as of 2027-01-02. Recent Dec 2026 claims include BTM lower ≥30 and some upper reductions (e.g. BT≤49); remain unverified / not peer-reviewed.
- Large Cube Benchmark: https://www.largecubebench.org/ (tracks solvers including the new 14.75 algorithms).

## Approximate bounds for small n
(Note: asymptotic not tight for n≤20; constructive U(n) in BoundHarness is higher but explicit.)

| n | ~lower 12.88 | ~upper 14.75 |
|---|---------------|-------------|
| 4 | 103 | 118 |
| 5 | 139 | 159 |
| 6 | 179 | 205 |
| 7 | 225 | 257 |
| 8 | 275 | 314 |
| 9 | 329 | 376 |
| 10 | 388 | 444 |
| 20 | 1192 | 1365 |
| 50 | ~5700 | ~6530 |
| 100 | ~19400 | ~22200 |

These are upper bounds only for large n; for n=4 the community window is ~35–54 OBTM.

## Practical God's algorithm in this repo
The universal constructive pipeline (reduction + Demaine-style BatchGroups + residual MITM + StageCap + facelet-mapped flip-aware edge pairing) always terminates for any n≥4 (memory permitting) and realises a concrete U(n). It follows the Θ(n² / log n) family. Next work: drive leftoverE→0 on 4×4 to measure tighter practical lengths, then port tighter constants / sorting-network / permnet techniques from arXiv:2611.11018v2 into BatchGroups/ClusterScheduler.

See BoundHarness, docs/GODS_NUMBER_NXN.md, docs/UNIVERSAL_NXN_ALGORITHM.md.

*Updated 2027-01-02 automation session. Algorithm for any size >3 is this constructive Θ(n²/log n) solver. Exact diameter open. Community 4x4 OBTM 54 verified (53 and newer claims unverified). Explicit asymptotic upper now 14.75. Ready for slotnet/permnet porting to tighten practical constants.*
