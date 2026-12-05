# Frozen working-copy replay

The deposited nine-page PDF at `10f9c1652d9ec78030f9b7441d1dc35a7b9018c3` contains 148,381 bytes. Two isolated local source extractions and a fresh, shallow GitHub checkout regenerated it byte for byte. On the fresh checkout the build left the working tree clean. The two local builds and the deposited PDF also agreed on the rasterized pixels of all nine pages under Poppler at 120 dpi.

Run [the verifier](rebuild_frozen.py) in a Git repository containing the frozen commit. It extracts the two source inputs directly from Git, builds in a fresh directory, and compares the entire result against the deposited object. The tested environment was Windows with Tectonic 0.17.0+20260731, its populated resource cache, and SOURCE_DATE_EPOCH=1796499939 (the original build timestamp). The verification succeeded with cached resources only. Matching another platform or resource bundle remains untested. The common SHA-256 is `a9442c70b169e0954ecb3baaadd40f99a4efe79e27dfe039cc215e1b95c04a4b`.

## Catalog handoff

At master commit `aca29276aa180af3c81ccc9f3aa06b4e2ae4d404`, the public reading catalog has G1 through G10. Its README distinguishes issued articles from draft links, and its CSV has separate fields for the reading and issued files, page counts and hashes. G11 is the next unused G number in that snapshot; recheck the destination branch before assigning it.

The entire freeze branch differs from that master in 299 files. Only 24 are inside the reviewed manuscript directory. For an issue PR, stage the selected paper and its applicable catalog, credits, and evidence files on the issue base. A full branch merge would carry unrelated director research. Use the actual final bytes for any issued-file hash, especially if the working-draft title or date changes. The verified hash above identifies the frozen working copy. It does not certify a separately issued PDF.
