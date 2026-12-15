"""One explicit Responses API call. No tools, redirects or automatic retries."""
import datetime as dt
import http.client
import json
import os
import re
import ssl
import time

from shared import Failure, need, provider, MAX_INPUT, MAX_ANSWER
import source

ORIGIN = "api.openai.com"
CAP = 2097152
DEFAULT = "gpt-6.2-sol"
# Published short-context standard input and output rates in USD per million tokens.
# This estimate ignores caching discounts or writes, credits and billing adjustments.
RATES = {DEFAULT: (2, 10), "gpt-6.3-astra": (8, 40),
         "gpt-6.1-terra": (1, 5), "gpt-6-luna": (0.1, 0.5)}
LEVELS = ("low", "medium", "high")
SENSITIVE = re.compile(r"sk-[\w.-]{16,}|(?:OPENAI_API_KEY\s*[:=]|Bearer\s+)\s*\S{10,}", re.I)

def plain(s, limit):
    text = provider.plain(s, limit)
    need(not SENSITIVE.search(text), "Credential-like text blocked.")
    return text

def options(model, level, cap):
    need(model in RATES and level in LEVELS and type(cap) is int and 128 <= cap <= 8192,
         "Unsupported model, effort or token limit.")

def request(prompt, model, level, cap):
    options(model, level, cap)
    return {"model": model, "input": plain(prompt, MAX_INPUT), "store": False,
            "service_tier": "default", "max_output_tokens": cap, "reasoning": {"effort": level},
            "tools": [], "tool_choice": "none"}

def issue(status, raw):
    # Provider error text can echo user input. Map only known codes to local messages.
    info = {400: "Request rejected. Check model or options.",
            401: "Credential rejected. Check expiry and the linked source.",
            402: "Billing required.", 403: "Access refused. Check model and project access.",
            404: "Operation or model unavailable.", 408: "Request timed out.",
            429: "Rate limit or quota reached.", 500: "Provider error.", 503: "Service unavailable.",
            504: "Provider timed out."}.get(status, "Unexpected response.")
    if status == 429:
        try:
            if json.loads(raw)["error"]["code"] == "insufficient_quota":
                info = "OpenAI API quota unavailable. Check the project and credits."
        except (TypeError, KeyError, ValueError, RecursionError):
            pass
    return Failure(f"OpenAI HTTP {status}. {info} No automatic retry.")

def send(key, body=None):
    key = source.valid(key)
    need(not os.environ.get("SSLKEYLOGFILE"), "Disable TLS key logging before a live call.")
    hdr = {"Authorization": "Bearer " + key, "Accept": "application/json",
           "User-Agent": "PCPOS-Research/1"}
    if body is None:
        method, path, data = "GET", "/v1/models", None
    else:
        check = request(body["input"], body["model"], body["reasoning"]["effort"],
                        body["max_output_tokens"])
        need(body == check, "Unsupported request fields.")
        hdr["Content-Type"] = "application/json"
        data = json.dumps(check, ensure_ascii=False, separators=(",", ":")).encode("utf8")
        need(key.encode() not in data, "Credential in request blocked.")
        method, path = "POST", "/v1/responses"
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx.load_default_certs()
    conn = http.client.HTTPSConnection(ORIGIN, context=ctx, timeout=240 if body else 25)
    try:
        conn.request(method, path, body=data, headers=hdr)
        reply = conn.getresponse()
        raw = reply.read(CAP + 1)
        need(len(raw) <= CAP and key.encode() not in raw, "Oversize or sensitive response blocked.")
        if reply.status != 200:
            raise issue(reply.status, raw)
        obj = json.loads(raw)
        need(isinstance(obj, dict), "Unexpected provider document.")
        return obj
    except (http.client.HTTPException, OSError, ValueError, RecursionError):
        raise Failure("OpenAI transport or JSON failed. Completion unknown. No automatic retry.") from None
    finally:
        conn.close()

def catalog():
    rows = send(source.get()).get("data")
    need(type(rows) is list and rows, "No valid model list received.")
    names = {i["id"] for i in rows if isinstance(i, dict) and type(i.get("id")) is str}
    return [model for model in RATES if model in names]

def validate(reply, model):
    need(reply.get("object") == "response" and reply.get("error") is None and
         reply.get("status") == "completed" and reply.get("incomplete_details") is None,
         "No completed response. Inspect usage before increasing the token limit.")
    need(reply.get("store", False) is False and reply.get("background", False) is False,
         "Unexpected provider response settings.")
    need(type(reply.get("model")) is str and model in RATES and
         re.fullmatch(re.escape(model)+r"(?:-\d{4}-\d{2}-\d{2})?", reply["model"]),
         "Unexpected model ID.")
    items = reply.get("output")
    need(isinstance(items, list), "Missing output.")
    texts = []
    for item in items:
        need(isinstance(item, dict) and item.get("type") in ("message", "reasoning"),
             "Unexpected output type.")
        if item["type"] == "reasoning":
            continue
        need(item.get("role") == "assistant" and item.get("status") == "completed"
             and isinstance(item.get("content"), list) and item["content"],
             "No complete assistant message.")
        for block in item["content"]:
            need(isinstance(block, dict) and block.get("type") == "output_text" and
                 isinstance(block.get("text"), str), "Only plain text output accepted.")
            texts.append(block["text"])
    return plain("\n".join(texts), MAX_ANSWER)

def usage(obj):
    data = obj.get("usage", {})
    if not isinstance(data, dict):
        return {}
    counts = {}
    for name in ("input_tokens", "output_tokens", "total_tokens"):
        i = data.get(name)
        if type(i) is int and 0 <= i <= 2**30:
            counts[name] = i
    if len(counts) != 3 or counts["total_tokens"] != counts["input_tokens"] + counts["output_tokens"]:
        return {}
    return counts

def audit(row):
    base = source.profile()
    base.mkdir(parents=True, exist_ok=True)
    with (base/"usage.jsonl").open("a", encoding="utf8") as f:
        f.write(json.dumps(row, separators=(",", ":")) + "\n")

def tally():
    rows = {}
    path = source.profile()/"usage.jsonl"
    if path.exists():
        with path.open(encoding="utf8") as f:
            for line in f:
                row = json.loads(line)
                model = row["model"]
                if model not in RATES:
                    continue
                s = rows.setdefault(model, dict(attempts=0, completed=0, missing_usage=0,
                                    input_tokens=0, output_tokens=0, estimated_usd=0))
                s["attempts"] += 1
                s["completed"] += int(row.get("success") is True)
                us = usage(row)
                if not us:
                    s["missing_usage"] += 1
                    continue
                s["input_tokens"] += us["input_tokens"]
                s["output_tokens"] += us["output_tokens"]
                a, b = RATES[model]
                s["estimated_usd"] = round((a*s["input_tokens"]+b*s["output_tokens"])/1000000, 8)
    return rows

def live(prompt, route, model, level, cap):
    need(route in ("parent", "guest"), "Unexpected route.")
    body = request(prompt, model, level, cap)
    key = source.get()
    meta = {"utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "source": route, "model": model, "level": level, "cap": cap,
            "input_bytes": len(prompt.encode()), "success": False}
    start = time.monotonic()
    result = {}
    try:
        result = send(key, body)
        text = validate(result, model)
        need(key not in text, "Sensitive text blocked.")
        meta.update(success=True, reported_model=result["model"])
    finally:
        meta.update(ms=int(1000*(time.monotonic()-start)), usage=usage(result))
        try:
            audit(meta)
        except OSError:
            meta["usage_log_unavailable"] = True
    return text, meta
