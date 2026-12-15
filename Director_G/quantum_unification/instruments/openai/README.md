# OpenAI Responses for the PCP-OS research environment

This Windows application sends one text question from the parent or from a temporary PCP-OS x86-64 guest. It uses the [existing Ethernet transport](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/8cc183261bf85ce7209cda194ca9de8cae4ae69a/Director_G/quantum_unification/instruments/gemini/README.md) and a separate parent adapter for the [OpenAI Responses API](https://developers.openai.com/api/reference/resources/responses/methods/create). The parent selects the provider and model before a question leaves the computer. No response is routed to another provider.

## Running the application

Use **OpenAI Parent.cmd** for Windows or **OpenAI PCP-OS.cmd** to boot a guest per question. **Offline echo** tests the selected route without a credential. **Send · Paid** sends one question, subject to API access and charges. The window defaults to GPT-6.2 Sol at low effort with a 2,048-token cap. Choose Astra, Terra or Luna in the same selector. The cap includes reasoning. The parent shows returned text and treats it as data. Neither program executes answers.

For the installed layout, keep `openai-harness`, `gemini-harness`, `gemini-kernel`, `vm` and `tools` under `work`. The launchers expect Windows Python at `.venv\Scripts\pythonw.exe` next to `work`. For a source checkout, the shared code can also be in the sibling `gemini` directory. The CLI supports `--work` to select the installation when booting. A parent-only request needs Python 3.11 or later and the sibling transport sources. The guest requires the installed research disk, measured Ethernet kernel, compiler, firmware, emulator and PyFatFS described in the transport documentation. The Windows panel uses Tk. Run only one guest at a time on a machine with limited disk space.

## Credentials and usage

The parent can reference one existing local UTF-8 environment file. The optional `link` command stores its absolute path under `%LOCALAPPDATA%\PCP-OS\OpenAI\source.json`. It does not copy the key. Use it again if the file moves. The reader expects one literal `OPENAI_API_KEY` assignment and ignores unrelated variables. It never executes the file. Replacing an expired key in the linked file takes effect on the next request. Without a reference file it reads the process environment. A broken reference fails closed.

From the installation root in PowerShell, the following checks require no model calls.

```powershell
$py = (Resolve-Path .venv/Scripts/python.exe).Path
$app = "work/openai-harness/openai_pcp.py"
& $py -IBO -X utf8 $app status
"Test question" | & $py -IBO -X utf8 $app parent
"Test question" | & $py -IBO -X utf8 $app guest
& $py -IBO -X utf8 $app usage
```

To use a different existing file, run `& $py -IBO -X utf8 $app link --env-file "C:\example\.env.local"`. Supply only a path. The authenticated `models` command tests catalog visibility. To send a question, use an existing UTF-8 input and a fresh output path.

```powershell
& $py -IBO -X utf8 $app guest --live --model gpt-6.3-astra --effort low --tokens 2048 --input question.txt --output response.txt
```

Limits are 16,384 input bytes, 32,768 reply bytes and 128–8,192 output tokens. A response can exhaust the token cap before completing. HTTP errors, invalid completions and mismatched models cause a failure. There is no automatic resubmission. If the provider has answered but the guest verification fails, the window labels the answer unverified. With CLI output enabled the answer is saved with suffix `.unverified`. A local failure or a timeout can still incur a charge.

The local `usage.jsonl` records model, route, UTC time, level, token cap, input size, provider completion, elapsed milliseconds and reported token counts. It omits text, request identifiers and keys. Provider completion and guest readback are separate events. Cost estimates use [standard rates](https://developers.openai.com/api/docs/pricing) checked 15 December 2026. Missing usage, rate changes, caching, billing adjustments and credits can change the actual amount.

## Execution and scope

The guest communicates over ARP, IPv4 and UDP using a private virtual Ethernet peer. The parent checks that the received bytes equal the submitted question, performs a single HTTPS request and compares the entire reply echoed by the guest. The guest receives no provider credential or general Internet route. The shared emulator name and build directory retain their original transport labels. No Google account or Gemini API call is involved. The two paths share the host, software and verification boundary.

Live requests go only to `api.openai.com`. Redirects, tools, streaming and provider-side response storage are disabled. The request uses `store=false`. OpenAI’s [service data controls](https://developers.openai.com/api/docs/guides/your-data) still apply. The local text filter rejects several credential-like patterns. It cannot detect all private information. Use only approved, nonsensitive questions. Temporary guest files contain the question. Ordinary cleanup does not guarantee secure erasure.

## Verification

Run `tests_openai.py` for local policy fixtures, `tests_panel.py` for two hidden-window checks including a guest boot, and `verify_bridge.py` for maximum-length offline readback. Use `-IBO -X utf8` on each. A moved installation can pass `--work` to the last test. For the measured results and interpretation limits see [the test record](EVIDENCE.md).
