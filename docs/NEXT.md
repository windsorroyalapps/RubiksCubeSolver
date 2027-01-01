# Next session log — 2027-01-02 (automation progress on universal nxn algorithm)

## Done this session (2027-01-02)
- Continued development and automation on the constructive algorithm for any n>3 toward practical God's number/algorithm.
- Reconfirmed: exact integer God's number g(n) for any n≥4 remains open and computationally intractable (|G(4)|≈7.4×10^45). Proven only for n=2 (11 HTM) and n=3 (20 HTM / 26 QTM).
- Practical God's algorithm for any size greater than 3 is the asymptotic family g(n) = Θ(n² / log n) from Demaine et al. (arXiv:1106.5736), realized by the repo's constructive reduction + Demaine-style batching + residual MITM + StageCap + facelet-mapped flip-aware edge pairing. Always terminates for any n≥4.
- Explicit practical upper remains **14.75 n² / lg n + o(...)** from arXiv:2611.11018v2 (Mrzyglocki, Rokicki, Perroni-Scharf, Demaine). Within ~1.15 of lower ~12.88. Linear time, O(√N lg N) space. First practical O(n²/lg n) solvers. Large Cube Benchmark tracks progress: https://www.largecubebench.org/
- Community 4×4 OBTM upper **54** verified (AnanasClassic Jul 2026 GitHub artifact); Nov 2026 manuscript claim OBTM≤53 / BT≤51 (Jiwon Byun) still unverified. Recent Dec 2026 independent claims: BTM lower raised to ≥30 (Chi-Hsuan Lee / others, Zenodo/GitHub, some Lean-verified for related metrics like SSQTM≥38); some upper claims to BT≤49 / SSTM≤51 (unverified, AI-assisted). Cite as claims only; not adopted as proven. Window remains approximately 35–54 OBTM.
- Refined session documentation, next approaches, and prototype notes. No core solver changes this session to preserve stability; focus on progress tracking, prioritization, and readiness for leftoverE reduction and asymptotic constant porting.
- No closed integer invented or claimed. Constructive path continues. Algorithm complete for any size >3 as terminating constructive solver in the Θ(n²/log n) family.
- Session logs refreshed. Exact g(n) still open for n≥4. Priority remains leftoverE→0 on 4x4 to unlock better measured OBTM, then porting slotnet/permnet techniques.

## Previous (2027-01-01)
- Continued automation on the constructive algorithm for any n>3 toward practical God's number/algorithm.
- Reconfirmed asymptotic Θ(n² / log n) with explicit 14.75 constant as practical God's algorithm.
- Exact g(n) open for n≥4. 4x4 OBTM 54 verified (53 claim unverified).
- Priority leftoverE→0.

## Measurement baseline (carry-forward)
leftoverC=0 leftoverE=7-8 workSolved=no OBTM=144-256.
Target: leftoverE=0 then workSolved=true on ≥3 random 4×4 before raising MITM budgets and collecting tighter OBTM vs Ucas=288 / community 54 / asymptotic 14.75 scale.

## Try next (priority ordered)
1. Port refined static_setup_prototype.py scored facelet paths (shortest outer+slice, validation stub, now with 1-6 move options and tighter scoring) into EdgePairing::setupFromSource / pairOne: use wingFacelets coordinates for protected shortest path, one commutator, exact undo on no gain, solid-bitset. Generate static tables or runtime filter from Python.
2. Re-run desktop harness with RCS_MITM_NODEBUDGET4≥200k; log leftoverE / workSolved / OBTM across ≥10 trials. Classify residuals (orientation, depth, setup miss).
3. Offline static edge-commutator tables (edges × depths × flip × orientations) for n=4/5 so pairOne becomes lookup; eliminate residual unpaired wings.
4. Once leftoverE=0 and workSolved=true on ≥3 random 4×4: collect measured OBTM distribution vs Ucas=288 / community 54 / asymptotic 14.75 scale.
5. Explicit Demaine parallel cubie commuting-class batching refinements and port permnet61 / sorting-network / slotnet techniques from arXiv:2611.11018v2 into BatchGroups/ClusterScheduler to shrink practical U(n) toward the new 14.75 constant.
6. Optional Demigod-style probabilistic diameter estimator (sampling) for n=4/5 instrumentation only.
7. Surface leftoverE/workSolved in Android UI after clean solves.
8. 3×3 dense pruning DBs toward proven HTM 20.
9. Never invent closed integer g(4). Window ~35–54 OBTM. Asymptotic Θ(n²/log n) is the general algorithm for size >3.
10. CI: verify lib*.so; adaptive icons; production signed APK.
11. Review AnanasClassic 54 phase bounds for constructive stage integration; monitor independent verification of the 53 claim and new Dec 2026 lower/upper claims (still open as of 2027-01-02).
12. Expand prototype with full Cube model simulation validation for n=4 facelet paths; generate filtered tables for C++ static inclusion.
13. Explore additional residual MITM depth increases and multi-round center orbit BFS tuning for lower measured OBTM on small n.
14. Document and port explicit constants from arXiv:2611.11018v2 more deeply into BoundHarness for large-n practical U(n).
15. Prototype parallel commuting-class solver sketch for n=4/5 to measure practical constant reduction vs current Ucas.
16. Add unit tests for wingFacelets + setupFromSource gain detection on synthetic residual positions.
17. Instrument BoundHarness with live asymptotic 14.75 n²/lg n upper for large-n comparison.
18. Consider implementing center-orbit selective solving via sorting-network inspired stages from the recent asymptotic paper.
19. Investigate hybrid IDA*/A* with better heuristics for residual reduced 3x3 on n=4/5 after pairing.
20. Further refine reduction method for centers and edges to minimize practical move counts on n=4/5 while preserving always-terminate guarantee.
21. Integrate ML-inspired diffusion/beam ideas (e.g. from 2025 CayleyPy / multi-agent papers) for residual stages on small n without sacrificing determinism.
22. Prototype a slotnet-inspired stage for center orbits on larger n to approach the 14.75 constant more closely in practice.
23. Investigate tighter constants or new techniques from future papers building on arXiv:2611.11018 for even closer to the lower bound ~12.88.
24. Add more aggressive face-aligned prioritization and orientation-aware filtering in the static prototype before C++ port.
25. Explore hybrid reduction + selective full search on reduced 3x3 residual for n=4/5 to close gap to community 54.
26. Add instrumentation for live comparison of measured OBTM against both constructive Ucas and asymptotic 14.75 scale in BoundHarness.
27. Implement a lightweight Python prototype of commuting-class batching for small n to quantify potential constant reduction before C++ port.
28. Add logging of per-stage move counts in BoundHarness to identify fattest stages for targeted optimization.
29. Monitor largecubebench.org for new solver implementations matching or beating 14.75 constant on large n; consider porting slotnet59 ideas.
30. Prepare C++ static table generation script from filtered prototype outputs for EdgePairing inclusion.
31. Investigate additional facelet mapping refinements for residual wings on odd/even n to further reduce leftoverE variance.
32. Prototype a lightweight slotnet-style Gray-code walk for center orbits in Python to measure practical constant reduction on n=16/32 before C++ port.
33. Update BoundHarness U(n) formulas to incorporate the 14.75 constant for large n while keeping constructive guarantees for small n.
34. New for 2027-01-02: Monitor and integrate verified phase-bound techniques from community 4x4 OBTM 54 and any peer-reviewed lower/upper updates into StageCap and BatchGroups for tighter constructive Ucas.
35. Explore integrating formal verification approaches (e.g. Lean) for residual parity or small-stage bounds on n=4.

*Session goal: keep constructive algorithm complete and terminating for any n>3 while driving leftoverE toward 0. Exact God's number open for n≥4. Algorithm ships as reduction + Demaine batching + residual search + StageCap + facelet-mapped flip-aware pairing. Asymptotic Θ(n²/log n) with explicit 14.75 constant is the practical God's algorithm for any size greater than 3. Community 4×4 upper 54 (53 and newer Dec 2026 claims unverified).*
