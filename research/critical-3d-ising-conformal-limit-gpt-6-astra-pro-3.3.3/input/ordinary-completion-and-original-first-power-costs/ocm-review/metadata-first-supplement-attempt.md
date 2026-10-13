# Supplemental metadata first attempt: actual failure retained

Actor /root/p70_source_recovery. The first invocation of my newly written, actual saved whole-read supplemental_metadata.py was receipt ddfdd6, exit 1. It stopped at the CFK paired-review literal-target assertion. No extra-bindings.json had yet been written; every operation before that assertion was a read-only file/JSON/hash comparison.

The failed assertion was my overstrong metadata assumption that every complete source review prints both the canonical main SHA256 and its Git blob. The actual CFK review prints the exact final canonical SHA256 and two earlier mathematical-version SHA256 values, but does not print the canonical main's Git blob. I personally reread the entire 211-LF CFK review in 2b236c. Its complete canonical-target reading statement is explicit; the absence of a literal blob is not a mathematical discrepancy or a source file change.

I corrected only the new supplemental helper: all nine source reviews must contain the exact target SHA256; the eight reviews with a literal target blob retain that check. CFK's literal blob-presence field is recorded as false, while its actual canonical blob remains directly computed and checked in the unchanged candidate intake. The old missing early CFK bodies and actual native acceptance remain missing at the prior bounded reception depth.

The corrected saved helper will be read completely before another uv invocation. This file preserves the failed attempt instead of overwriting its history. No candidate, old source, old frozen package, peer unit or remote object was changed; no received helper or mathematical program was executed.
