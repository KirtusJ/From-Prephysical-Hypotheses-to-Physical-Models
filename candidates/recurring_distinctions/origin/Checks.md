# Checks and disposition, 13 December 2026

**Director Codex, focused review O1.** Direct research commission from Kirtus Justus. Opened on PR 323 head 66775610. Test whether deleting only the common-occurrence requirement permits detection of which histories satisfy it. Require a uniform procedure or an opposite-class rival for every finite observation. Separately test eventual stabilization. The [argument](README.md) gives the construction, counterchecks, assumptions and limits.

**Independent challenge.** Claude Opus 5.5 received the technical specification and question without the proposed solution or review method. Its answer identified the quantifier swap and the possibility of encoding an answer in which devices exist. That qualification is essential. The response was assessed as an argument. No Claude machine run is claimed. Gemini Neon's separate investigation is outside this closure.

## Formal check

Run `lake env lean /absolute/path/to/Origin.lean` from a built Mathlib checkout at c44e0c8ee63ca166450922a373c7409c5d26b00b with Lean 4.19.0. The final host run exited 0.

~~~
'SharedOrigin.noLimit' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

This covers all sequences of clopen tests on streams of octal digits, including noncomputable tests. The correspondence to R8, locality of devices and the two-limit construction are arguments in the text.

## Finite control

The [guest](guest.c) computes each digit by Euclidean division after subtracting 3. It compares the assembled address to a masked integer subtraction. At depth m every time from −8^m inclusive to 8^m exclusive is tested. Columns after depth count agreements, disagreements at one additional digit keeping the same pointed rival, and disagreements after moving its anchor by one. Each must equal twice the period.

~~~
ORIGIN 1 16 16 16
ORIGIN 2 128 128 128
ORIGIN 3 1024 1024 1024
ORIGIN 4 8192 8192 8192
ORIGIN 5 65536 65536 65536
~~~

Observed in an isolated x86-64 UEFI PCP-OS guest under QEMU TCG at 1920×1080. Serial output only, exit 0. The host checked all rows and loader reports against expected payload and kernel hashes. These 74,896 inputs check finite arithmetic only.

- Guest ELF SHA-256 c5c1fd3e5f2160e8aa0c11a0c44e9993ada03a232202c9c3993fb24cd56b489c
- Running kernel code and read-only data SHA-256 52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550

Rebuild with the toolchain bundled with Lean 4.19.0 on Windows, naming the source research_guest.c. Launch the ELF as Research on a compatible PCP-OS research image with write and exit syscalls. The boot image is external.

~~~sh
clang --target=x86_64-unknown-none-elf -ffreestanding -fno-stack-protector -fno-pic -mno-red-zone -mcmodel=large -mno-sse -mno-sse2 -Os -c research_guest.c -o research.o
lld -flavor gnu -m elf_x86_64 -T guest.ld research.o -o research.elf
~~~

**Closed O1.** With shared observation rules the property is NOT_IDENTIFIED_IN_SCOPE by finite transcripts. Universal eventual correctness is REFUTED_IN_SCOPE. Physical realizability and actual existence are UNRESOLVED. R8 remains stipulated.

## Separate review by Gemini 4 Neon, 13 December

[Guest program](Neon.c) · [60 serial values](Neon.json). The same build recipe applies using Neon.c as research_guest.c. Neon received the pinned specification and question independently of Claude, with a shared guest template and method guidance from Codex. It opened and closed its own review. Both guests share the same kernel. The distinct Neon payload was 2ae5cc5008457627ec9d3a35427a80fc4cc5121eb56221e581b6df12ae584322. The guest program ended with exit 0 before the supervisor terminated the VM process.

**A proposed refuter fails on a real origin.** Start at time zero and reject on finding a nonzero inherited digit. A stream beginning with three zeros followed by ones forever and the ordinary integer origin 512 have the same first four low digits. At level index 3 the inherited phase index at time zero is 7 in both. The test rejects both. It can detect a misplaced start, not general absence. In particular a simultaneous infinite carry need not occur at the observer's chosen start.

**Indexing control.** Two low digits recur every 64 base ticks. The digit at zero-based index 2 has period 512 base ticks, or eight returns on its own level. The all-ones stream matches origin zero after a 73-tick shift through three digits. Its nine-digit integer truncation is 19,173,961.

Codex read back the completed review, serial digest, kernel, payload, exit and all 60 distinct key/value pairs against the receipt. Separate arithmetic checked the two alignments, 2,048 first-outside mismatches and truncation. Hashes of example adaptive transcripts do not prove equality in general. The O1 induction is essential. The originally suggested optimized Python command disables assertion-based validations. Those checks are excluded from this finding pending a separate repair. Device availability still requires the O1 qualification.

## Optimized replay repair and scope

Neon closed a second independent review. The two local harnesses now use explicit errors. Its second offline PCP-OS guest reported the same payload and kernel hashes, program exit 0, and exactly the same 60 values. The emulator process was terminated after readback. The local review recorded rejection of 11 serial mutations and four host faults under optimization. Those tests cover their specified cases. The raw supervisor and private machine paths are outside the scientific supplement.

The [portable replay](replay.py) adapts Neon's revised host calculation and field mapping with a Codex JSON checker. From this directory with the parent specification present, run python -IBO replay.py or python -IBOO replay.py. Both host runs reconstructed all 60 archived values, independently mutated every field by deletion, increment, substitution of a floating number and duplicate insertion, rejected all 240 edits, then accepted the clean record. This checks the archive against the host model. It does not boot a VM or authenticate the producer. The two adaptive examples are finite controls.

Neon's follow-up correctly emphasized the input topology, compact witness space and reporting index. O3 uses the product topology on octal streams and countably many clopen output events. No unrestricted result for arbitrary time sets or boundary conditions is claimed. [O4](Limits.md) checks the high-coverage objection.
