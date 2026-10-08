# Batch 18 handoff: six-vertex Harnack certificate

Continue from main `3adb982ecb10570ee97f56512b92574e885ef91e`, whose ENTRY already records batch 17. The current task is still the complete [original problem](../input/problem.md).

This continuation proves a computer-assisted extension of the finite even-source inequality Q(y,b,c,d)>=G_xy Q(x,b,c,d): all finite graphs of at most six vertices, all finite graphs of cycle rank at most four, and tuple-preserving degree-at-most-three elimination to a six-vertex core. All couplings may be finite, unequal and nonnegative, and physical marked coincidences are retained. The new finite base has 53,248 cases; the two C++ algorithms and the full Python recomputation agree, with 27,300 positive values and 25,948 zeros. A separate exact physical-spin regression checks 248,832 tuple/coupling cases. The physical regression is not the arbitrary-coupling proof.

The analytic degree-three elimination generates only nonnegative pair interactions and preserves the remaining marginal exactly. Degree-four elimination of an equal-coupling star generates a strictly negative four-body coefficient, so extending the same pair-only step is invalid. This is a method obstruction, not a Harnack counterexample.

[Complete proof and failure record](../work/even-source-six-core-batch18.md).
[Six-vertex execution summary](../check/even_source_six_core_batch18_result.json).
[Physical regression](../check/even_source_physical_batch18_result.json).
[Source and verification scope](../input/batch-18-source.json).

No nonauthor review was performed in this continuation. The two independent algorithms and Python reimplementation were all written and run by Lacia; prior FC/LK reviews are not being counted as review of the new theorem. The full CSV is reproducible from the checked generator, and its SHA-256 is in the result JSON. It is retained in the conversation artifact, not asserted to be a GitHub file.

The original critical positive Binder amplitude is still missing. Source motion retains G_xy^2, an actual cubic exterior cannot in general be replaced by pair interactions on six terminals, and no new NS/CP mean lower bound is proved. Pure-power normalization, full-mesh uniqueness and the complete non-Gaussian Möbius limit remain open. This handoff supplements, and does not withdraw or upgrade, the batch-17 status.
