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
