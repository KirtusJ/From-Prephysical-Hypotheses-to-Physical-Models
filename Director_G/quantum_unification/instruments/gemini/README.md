# Gemini research harnesses

Two Windows entry points use one paid model, Gemini 4 Neon, with a fresh question on each invocation. The Windows parent can ask directly. The other route requires a program running under PCP-OS to originate the request, receive the answer over a private virtual network and return exactly the bytes it received. Both routes ultimately use Google's service.

[Observed results and failure record](EVIDENCE.md) · [Machine-readable fixture receipt](checks.json)

## Open a window

In the installed `work/gemini-harness` folder, open **Gemini Parent.cmd** or **Gemini PCP-OS.cmd**. Enter plain text. **Offline echo** tests the route locally. **Send to Neon · Paid** makes one API request. No answer executes as code. Closing a busy window waits for the current operation to finish. Each question stands alone. Save any text you want to keep.

**Configure Gemini.cmd** checks the pasted key against Google's model catalog, then stores it for this Windows account using [DPAPI](https://learn.microsoft.com/en-us/windows/win32/api/dpapi/nf-dpapi-cryptprotectdata). This replaces a saved credential only after validation. Manage and revoke keys in [AI Studio](https://aistudio.google.com/api-keys). Keep the key out of questions, files, screenshots and command-line arguments. A saved credential takes precedence over a process-scoped `GEMINI_API_KEY`. The client creates no global environment variable.

## Command line

From the workspace root in PowerShell, use the existing Python environment. PowerShell's pipeline wraps the prompt with a line ending. To preserve exact UTF-8, supply a file.

```powershell
$py = ".\.venv\Scripts\python.exe"
$app = ".\work\gemini-harness\gemini.py"
& $py -IBO -X utf8 $app status
& $py -IBO -X utf8 $app verify
& $py -IBO -X utf8 ".\work\gemini-harness\tests_console.py"
"Hello from the guest" | & $py -IBO -X utf8 $app guest
& $py -IBO -X utf8 $app usage
```

`models` checks Google's catalog. It does not request inference. The next two examples explicitly request paid inference. Create a UTF-8 question file first. Choose an unused destination.

```powershell
& $py -IBO -X utf8 $app parent --live --input .\question.txt --output .\parent.txt --tokens 2048
& $py -IBO -X utf8 $app guest --live --input .\question.txt --output .\guest.txt --tokens 4096 --level low
```

The CLI reports metadata on stderr and returns the answer on stdout unless a new output file was selected. If the provider returned text and the guest verification subsequently failed, an explicitly requested output file can receive a separate `.unverified` suffix. Check the exit code and receipt. The GUI labels recovered text. Never use a failed exchange as evidence of delivery.

## Costs and privacy

* Choose low, medium or high reasoning effort. The per-request output cap is 128–8,192 tokens. This includes [thinking tokens](https://aistudio.google.com/docs/thinking#token-limits). A hard question can consume the cap and return no answer. Calls never retry or switch models automatically.
* Input is limited to 16,384 bytes and a delivered reply to 32,768 bytes. These are UTF-8 byte limits. A long provider response can incur charges even if it fails delivery. Split difficult questions by claim.
* The parent uses HTTPS with a fixed hostname, no redirect or user-selected endpoint, no model tools, and [Interactions](https://aistudio.google.com/docs/interactions-overview) with `store=false`. Provider-side handling remains subject to Google's policies. Protect the host and send only material authorized for Google.
* `%LOCALAPPDATA%\PCP-OS\Gemini` holds the encrypted credential and `usage.jsonl`. Receipts contain timestamps, usage counts, request settings, provider completion and timing. They contain no questions, model answers or keys. The credential is recoverable by programs running as the same Windows user. The old key must be revoked separately if compromised.
* `usage` computes a local estimate from reported token counts. It applies [$3 per million input tokens and $15 per million other tokens](https://aistudio.google.com/docs/models/gemini-4-neon#pricing), checked 15 December 2026. It omits unreported calls, discounts, tax and other adjustments. It does not impose an account spending cap. Provider completion and verified guest delivery are different events.

## What runs on PCP-OS

1. The launcher hashes the base image, kernel and linker layout, creates a temporary disk, and compiles a freestanding x86-64 client containing the selected question and a fresh 128-bit session value. The question is compiled as an array of bytes. The parent supplies a single `net_image=` grant containing the client SHA-256. No API key enters the image. Temporary files include the prompt and are cleaned up after the run. This is ordinary file deletion, with no guarantee of media erasure.
2. QEMU boots at 1920 × 1080 using UEFI, one virtual CPU, 256 MiB RAM and a single legacy virtio-net adapter. Only a [local QEMU stream](https://www.qemu.org/docs/master/system/invocation.html) on an ephemeral IPv4 loopback port reaches the peer. There is no bridge to a physical LAN, no IP forwarding and no general Internet access from this guest. The previous offline image stays unchanged.
3. The kernel measures itself, quiesces the firmware-owned virtual NIC, and uses the existing digest grant for `/dev/ethernet`. The guest resolves the parent using [ARP](https://www.rfc-editor.org/rfc/rfc826), then sends [IPv4](https://www.rfc-editor.org/rfc/rfc791) and [UDP](https://www.rfc-editor.org/rfc/rfc768) datagrams. It uses 10.72.0.2 and the local peer at 10.72.0.1. It has no DNS, gateway, persistent listener or general-purpose socket stack. Boot-time discovery packets are discarded without an answer. The transport assumes a reliable QEMU stream.
4. The parent checks both measurements, sequence, size, nonce, checksums and byte equality with the approved question. Only then can the live resolver run once. The guest validates the response and returns the exact data. The launcher checks byte equality, a full exit record and frame reclamation. The original disk is rechecked. Checksums and the session value detect mistakes. They do not authenticate a malicious host.
5. `verify` tests invalid inputs and provider replies, then boots five fresh guests. A wrong executable grant, damaged UDP packet, wrong session value and wrong response CRC must each fail for the intended reason. A maximum-size UTF-8 exchange must pass. All these tests avoid external services.

The communication path exercises a real virtual NIC. It is a calibration and transport check within a shared host. An independent mathematical proof, a second physical machine or an independent external reviewer provides other kinds of evidence.

## Rebuild the network profile

The profile reuses the existing Windows research setup. Put these files in `work/gemini-harness`. It expects the research disk and OVMF under `work/vm`, QEMU under `work/tools/qemu`, the project's Python 3.14 virtual environment with PyFatFS and Tk, and clang and lld from the Lean 4.19.0 Windows toolchain. A build also uses Git, a [PCP-OS checkout](https://github.com/KirtusJ/pcp-os/tree/181b7fce1d4117778918cec441925fda9271fabf) in `work/sol-store-1212` and the portable GNU Rust 1.91.1 compiler in `work/sol-ship/rust/toolchains/1.91.1-x86_64-pc-windows-gnu`. Use `kernel.py --help` for alternate locations. Network access is needed initially to obtain pinned build dependencies. Close active guests before rebuilding.

```powershell
& $py -IBO -X utf8 ".\work\gemini-harness\kernel.py"
& $py -IBO -X utf8 $app verify
```

The [bare-metal target](https://doc.rust-lang.org/rustc/platform-support/x86_64-unknown-none.html) is installed inside the build directory. No system Rust change is needed. The build stages source outside the OS checkout. Two narrowly scoped annotations accommodate the older compiler's CPUID signature. The emulation-only handoff in `handoff.rs` follows [virtio 1.2 §2.4](https://docs.oasis-open.org/virtio/virtio/v1.2/virtio-v1.2.html). It leaves the existing driver and grant checks in place. This local research kernel has not been qualified for hardware. An unexpected image hash stops launch. Inspect any different build before changing pins.

The build checks for 10.35 GiB of free space before starting and a boot requires 10.2 GiB before creating its private 65 MiB image. A forced host crash can leave that image behind. No installation, source publication or usage check requires exporting the credential directory.
