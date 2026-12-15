"""Offline, full-size messages on a disposable, networked PCP-OS research boot."""
import argparse
import json
from pathlib import Path
import sys
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parent))
from openai_pcp import dispatch, ROOT
from shared import MAX_INPUT, MAX_ANSWER, need

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--work", type=Path, default=ROOT.parent)
    a = p.parse_args()
    prompt, response = "π" * (MAX_INPUT//2), "Ω" * (MAX_ANSWER//2)
    held = []
    with patch("source.get", return_value=None), \
         patch("responses.send", side_effect=RuntimeError("Offline only")), \
         patch("responses.live", return_value=(response, {"model_calls":0})) as mock:
        out, d = dispatch(prompt,"guest","gpt-6.2-sol","low",8192,True,a.work,held)
        need(mock.call_count == 1 and mock.call_args.args[0]==prompt,"Invalid test invocation.")
        need(out==response and held==[out],"Payload changed.")
        need(d["ethernet"]["bytes_from_guest"]==MAX_INPUT and d["ethernet"]["reply_bytes"]==MAX_ANSWER,
             "Unexpected length.")
        print(json.dumps(d,sort_keys=True))

if __name__=="__main__":
    main()
