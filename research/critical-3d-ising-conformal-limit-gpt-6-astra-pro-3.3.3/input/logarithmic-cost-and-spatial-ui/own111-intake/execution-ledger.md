# Execution ledger: bounded CGP intake

Agent /root/new_unit_intake; 2026-10-09 UTC. Only this new scratch package is writable. The fixed source ref is 53e6c9c0f508a950734a632bd6281966179340a0; the true tree is 2889a71b064fad871d8614d4ee8e162d65281a9d.

There are six actual immutable GitHub fetch_file GETs. Their complete tool responses and decoded bodies are retained. The root snapshot was read locally and is not counted as another GET.

Metadata executions, in actual order:

1. `uv run --no-project python` inline: parsed the supplied root snapshot and listed the exact CGP source path/blob/size bindings. Successful, before context compaction.
2. `uv run --no-project python` inline: inspected the raw archive keys and six object identities. Successful, before context compaction.
3. `uv run --no-project python` inline: inspected the archive text-field keys and wrapper structure. Successful.
4. `uv run --no-project python own111-completed-geometry-intake/verify_metadata.py`: verified all six GET bodies against response and true-tree paths, extracted and verified all six historical raw objects, checked both canonical navigation maps and the unique v1/v2 changed line. Successful. The actual changed strings were displayed and read.
5. `uv run --no-project python own111-completed-geometry-intake/seal_packet.py`: copies only the explicitly selected existing source bodies and their old locator ledger into this new packet, writes the exact read scope and identities, and freezes all packet files other than freeze itself. This ledger becomes authoritative only on successful completion and a displayed final freeze identity; a failure would require a separate correction before handoff.

No mathematical program, enumeration, simulation or symbolic scan was run. Metadata identity comparisons are not mathematical tests. No received helper, archive root_identity_helper, or AGENTS2 was executed/read as instruction. No Forum or external communication was accessed. No old packet, repository path, other unit or remote object was modified.

Reading counters count disjoint source ranges, not repeated displays or canonical/raw duplicates. Fresh main/review/report/audit is 487 LF; fresh selected mathematical comparison is 370 LF. Retained comparison portions are 556 LF of mains plus 503 LF of the two prior complete reviews. Archive/identity JSON is inspected as metadata, not counted as whole mathematical reading. The initial tool-output truncation was repaired by two full review ranges.
