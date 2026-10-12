# Publication boundary

The publishable preparation packet is exactly the file list in freeze.json, plus freeze.json itself. Do not recursively copy this directory.

The subdirectory local-inspection-only/ contains the independently downloaded Newman original PDF, three whole-page renderings, and a raw web retrieval containing primary text. Those five original inspection objects, including any duplicate legacy acquisition paths under primary/, are for local source inspection only. They are excluded from the publishable freeze file set and must not be archived in Git candidate/review packages.

local-inspection-manifest.json records their URLs, reading scope, and byte hashes without reproducing their text or images. The preparation report contains this reviewer's own understanding and the exact primary page range actually read.

No ACM or CMS candidate was received before this preparation freeze. SSG was fully read as a new prerequisite; its separate completed review was reported by root but its text and result have not been received here. MSB is retained under this same reviewer's actual earlier completed nonauthor-review role.
