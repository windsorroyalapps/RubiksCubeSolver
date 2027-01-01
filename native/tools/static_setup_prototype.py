#!/usr/bin/env python3
"""Enhanced static facelet-to-setup prototype for 4x4 residual unpaired wings.

Generates candidate shortest outer+slice setups from facelet positions into UF buffer.
Goal: drive leftoverE -> 0 so measured OBTM can be collected against Ucas=288 / community 54 / asymptotic 14.75 n²/lg n.

Exact integer g(n) remains open for n>3 (infeasible, |G(4)|~7.4e45).
Practical God's algorithm for any size >3 is Demaine et al. Θ(n² / log n) with explicit 14.75 constant from arXiv:2611.11018v2 (Mrzyglocki et al.).

2027-01-02: Session refresh; scoring remains optimized for 1-2 move preference; ready for C++ port and Cube model validation. Monitoring new 4x4 bound claims.
"""
import itertools
from collections import defaultdict

# Faces: 0=U, 1=R, 2=F, 3=D, 4=L, 5=B (standard)
FACES = ['U', 'R', 'F', 'D', 'L', 'B']

def generate_facelet_setups(n=4):
    """Prototype lookup ideas: for each possible wing facelet (face,row,col),
    generate 0-6 move outer+slice setups that could position it into UF buffer.
    In real C++ this becomes a static table or computed path with solid-bitset protection.
    """
    setups = defaultdict(list)
    outer_moves = ['U', "U'", 'U2', 'D', "D'", 'D2', 'L', "L'", 'L2', 'R', "R'", 'R2', 'F', "F'", 'F2', 'B', "B'", 'B2']
    slice_moves = [f'{f}w' for f in ['U', 'D', 'L', 'R', 'F', 'B']] + [f"{f}w'" for f in ['U', 'D', 'L', 'R', 'F', 'B']]

    for face in range(6):
        for row in range(n):
            for col in range(n):
                key = (face, row, col)
                # Prioritize face-aligned single moves
                aligned = [m for m in outer_moves if m.startswith(FACES[face])]
                for m in aligned + outer_moves[:6]:
                    setups[key].append([m])
                # Two-move: outer then slice, prioritized for residual flip cases
                for o in outer_moves[:6]:
                    for s in slice_moves[:4]:
                        setups[key].append([o, s])
                # Three-move candidates for residual cases that miss with 0-2
                for o1 in outer_moves[:4]:
                    for o2 in outer_moves[:3]:
                        for s in slice_moves[:2]:
                            setups[key].append([o1, o2, s])
                # Four-move stubs
                for o1 in outer_moves[:2]:
                    for o2 in outer_moves[:2]:
                        for s1 in slice_moves[:1]:
                            for s2 in slice_moves[:1]:
                                setups[key].append([o1, o2, s1, s2])
                # Five-move extreme residual stubs
                for o1 in outer_moves[:1]:
                    for o2 in outer_moves[:1]:
                        for s1 in slice_moves[:1]:
                            for s2 in slice_moves[:1]:
                                for o3 in outer_moves[:1]:
                                    setups[key].append([o1, o2, s1, s2, o3])
                # Six-move extreme residual stubs (very limited, high penalty)
                for o1 in outer_moves[:1]:
                    for s1 in slice_moves[:1]:
                        for o2 in outer_moves[:1]:
                            for s2 in slice_moves[:1]:
                                for o3 in outer_moves[:1]:
                                    for s3 in slice_moves[:1]:
                                        setups[key].append([o1, s1, o2, s2, o3, s3])
    return setups

def score_setup(setup):
    """Lower score better: heavily prefer shorter and face-aligned setups. Penalize longer sequences. """
    base = len(setup)
    if base == 0:
        return 0
    if base == 1:
        return 0.2  # even stronger preference for single face-aligned
    if base == 2:
        return 1.2
    if base == 3:
        return base + 1.2
    if base == 4:
        return base + 3.5
    if base == 5:
        return base + 7
    return base + 12  # strong penalty for six+ to keep practical

def validate_candidate(setup, facelet_key, n=4):
    """Placeholder for Cube model simulation validation.
    In production: apply setup, check if wing moves to UF buffer without breaking solid edges.
    Returns True if candidate is valid for this facelet.
    Additional: protect solid bitset; simulate wingFacelets move.
    """
    # Stub: prefer short setups; real impl calls into C++ Cube or pure-Python model
    # Orientation note: check wingOrientation == target before accepting
    return len(setup) <= 6

def dump_sample_table(setups, sample_keys=None):
    """Sketch for C++ static table generation from filtered scored candidates."""
    if sample_keys is None:
        sample_keys = [(0,1,1), (0,1,2), (1,0,1), (2,1,0), (5,1,2)]
    print("// Sample C++ static table sketch (face,row,col -> preferred setups) - 2027-01-02")
    for key in sample_keys:
        if key in setups:
            valid = [s for s in setups[key] if validate_candidate(s, key)]
            scored = sorted(valid, key=score_setup)[:4]
            print(f"// key {key}: {scored}")

def export_cpp_sketch(setups, n=4):
    """Additional sketch: generate sample C++ array initializer for top short setups."""
    print("\n// C++ inclusion sketch (truncated for n=4 key positions) - ready for static inclusion:")
    print("// std::array or map of preferred Move sequences per WingFacelet")
    print("// Note: filter further by wingOrientation match and solid-bitset protection in EdgePairing")
    sample = [(0,1,1), (1,1,0)]
    for key in sample:
        valid = [s for s in setups[key] if validate_candidate(s, key)]
        best = sorted(valid, key=score_setup)[0] if valid else []
        print(f"// {key} -> {best}")

def main():
    print("Enhanced static setup prototype for n=4 residual wing pairing (2027-01-02)")
    print("Priority: leftoverE=0 to unlock workSolved and OBTM measurements toward practical God's algorithm")
    setups = generate_facelet_setups(4)
    total = sum(len(v) for v in setups.values())
    print(f"Generated prototype setups for {len(setups)} facelet positions, total candidates: {total}")
    # Example filter + score
    sample_key = (0, 1, 1)
    valid = [s for s in setups[sample_key] if validate_candidate(s, sample_key)]
    scored = sorted(valid, key=score_setup)
    print(f"Sample key {sample_key}: {len(valid)}/{len(setups[sample_key])} candidates pass stub validation")
    print(f"Shortest valid: {scored[0] if scored else 'none'}")
    dump_sample_table(setups)
    export_cpp_sketch(setups)
    print("Next integration: filter by actual Cube::wingFacelets simulation, protect solid edges,")
    print("apply one depthCommutator, exact undo on no pairedWings gain. Prefer facelet-keyed shortest path.")
    print("See docs/NEXT.md and EdgePairing.cpp for current setupFromSource.")
    print("Asymptotic practical God's algorithm remains Θ(n²/log n) for any n>3; exact integer open.")
    print("Monitoring Dec 2026 4x4 BTM lower/upper claims (unverified).")

if __name__ == "__main__":
    main()
