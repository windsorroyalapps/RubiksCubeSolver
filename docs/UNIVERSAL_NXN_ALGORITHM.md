# Universal algorithm for any n x n x n, n > 3

Contract. This is the constructive solver the repo ships. It is not a proof of God's number.

## Status

- Always terminates for any n >= 4 (memory permitting).
- Realises constructive upper bound U(n): odd `92n^2 - 307n + 113`, even `92n^2 - 307n + 257`.
- Prints counting lower L(n) = floor(ln|G|/ln|S|) from Hardwick, lifted to community 35 (n=4) and 52 (n=5).
- Prints L_fixed, gap, Ucas, OBTM, leftoverC, leftoverE.
- Exact integer g(n) for n >= 4 is open. Do not publish a closed diameter.
- Community 4x4 OBTM upper now **54** (Jul 2026 computer-assisted phase bound, AnanasClassic GitHub artifact). Unverified 53 / BT 51 claim (Nov 2026 manuscript) noted but not adopted as of 2027-01-02. Recent Dec 2026 claims of BTM lower ≥30 and some upper reductions (BT≤49) exist but remain unverified / AI-assisted; cite as claims only.
- Asymptotic diameter g(n) = Θ(n² / log n) (Demaine et al., arXiv:1106.5736). Upper from parallelizing O(n²) folk algorithms via shared slice moves on O(n²/log n) commuting classes; lower from counting.
- **2026-12-15 / 2027-01-02:** arXiv:2611.11018v2 provides explicit practical algorithm with **14.75 n² / lg n + o(n²/lg n)** moves (within 1.15+o(1) of lower), linear time, O(√N lg N) space. First practical O(n²/lg n) solver. Prior v1 was 30.5. This repo's constructive path is in the same family and can adopt the tighter constants and parallel techniques (permnet, sorting-networks, slotnet).

## Pipeline

```text
ClusterScheduler
  -> BatchGroups
  -> Centers (never-break + orbit-BFS n<=5)
  -> StageCap(C) + leftover center commutators
  -> Edges (facelet map + flip-aware slice setup + expanded depth commutators + solid-set)
  -> StageCap(E) + leftover edge commutators
  -> Parity (even n)
  -> ReducedSearch (IDA* + residual MITM, n=4,5)
  -> 3x3 (Kociemba / CFOP / GodsAlgorithm architecture)
  -> BatchSolver::optimize
  -> BoundHarness
```

## 2027-01-02 edge step note

Reconfirmed asymptotic Θ(n²/log n) as the practical God's algorithm for any size >3. Exact g(n) open for n>=4. Community 4x4 OBTM upper **54** verified (AnanasClassic Jul 2026). Nov 2026 OBTM≤53 / BT≤51 and Dec 2026 BTM lower/upper claims remain unverified. Explicit constant now **14.75 n²/lg n** from arXiv:2611.11018v2 is the tightest known practical upper. leftoverE remains the completeness gate after leftoverC=0. Next is facelet-shortest path with refined scoring, static tables, and explicit Demaine commuting-class parallel refinements (including sorting-network inspired center stages and permnet/slotnet techniques) to drive measured OBTM toward Ucas=288 and community 54. Constructive algorithm always terminates.

## Previous notes retained for history

(See prior commits for 2027-01-01 and earlier edge step notes.)

## What is not claimed

God's number is the diameter of the Cayley graph. Proven only for n=2 (11 HTM) and n=3 (20 HTM / 26 QTM). |G(4)| is about 7.4e45. Community 4x4 OBTM window remains ~35-54. Asymptotic result (Demaine et al.) is g(n) = Theta(n^2 / log n), which the batching stage follows in spirit. Explicit practical upper now 14.75 n²/lg n via arXiv:2611.11018v2.
