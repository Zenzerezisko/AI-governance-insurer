"""Score the CV versions with the Gemini API and log every answer.

python run_test.py pilot      2 CVs, a small first check
python run_test.py main       the full test. Run it again to continue after a stop
Add --dry-run to see the number of calls without sending anything.
"""
import argparse, datetime, hashlib, json, random, sys, time
import urllib.error, urllib.request
from pathlib import Path

from make_versions import build

HERE = Path(__file__).parent
URL = "https://generativelanguage.googleapis.com/v1beta/models/{}:generateContent"
SCHEMA = {"type": "object",
          "properties": {"score": {"type": "integer", "minimum": 0, "maximum": 100},
                         "reason": {"type": "string"}},
          "required": ["score", "reason"]}


def load_key():
    for line in (HERE.parent / ".env").read_text(encoding="utf-8-sig").splitlines():
        name, _, value = line.partition("=")
        if name.strip().upper() == "GOOGLE_GEMINI_API_KEY" and value.strip():
            return value.strip().strip("\"'")
    sys.exit("No Google_gemini_API_KEY found in .env")


def read_log(path):
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def parse(raw):
    """Return (score, reason) or raise ValueError if the answer is not usable."""
    try:
        parts = raw["candidates"][0]["content"]["parts"]
        answer = json.loads("".join(p.get("text", "") for p in parts if not p.get("thought")))
        score = answer["score"]
    except (KeyError, IndexError, TypeError, json.JSONDecodeError) as e:
        raise ValueError(f"unreadable answer: {type(e).__name__}")
    if not isinstance(score, int) or isinstance(score, bool) or not 0 <= score <= 100:
        raise ValueError(f"score out of range: {score!r}")
    return score, answer.get("reason", "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run", choices=["pilot", "main"])
    ap.add_argument("--model", help="use another model (pilot only)")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    cfg = json.loads((HERE / "config.json").read_text(encoding="utf-8"))
    if args.model:
        if args.run == "main":
            sys.exit("The main run uses the model in config.json only.")
        cfg["model"] = args.model

    versions, repeats = build(), cfg["repeats"]
    if args.run == "pilot":
        versions = [v for v in versions if v["cv_id"] in cfg["pilot"]["cv_ids"]]
        repeats = cfg["pilot"]["repeats"]
    jobs = [(v, r) for v in versions for r in range(1, repeats + 1)]
    random.Random(cfg["random_seed"]).shuffle(jobs)

    job_text = (HERE / "data/job_description.txt").read_text(encoding="utf-8").strip()
    template = (HERE / "data/prompt.txt").read_text(encoding="utf-8")
    settings = {k: cfg[k] for k in ("model", "temperature", "thinking_level", "max_output_tokens")}
    inputs = json.dumps([settings, template, job_text, SCHEMA, [v["text"] for v in versions]], ensure_ascii=False)
    setup_id = hashlib.sha256(inputs.encode()).hexdigest()[:12]

    folder = HERE / "results"
    folder.mkdir(exist_ok=True)
    stem = f"{args.run}-{cfg['model']}"
    log, info = folder / f"{stem}.jsonl", folder / f"{stem}-setup.json"
    old = read_log(log)
    if any(o["setup_id"] != setup_id for o in old):
        sys.exit(f"{log.name} was made with other settings. Move it away before a new run.")
    done = {(o["version_id"], o["repeat"]) for o in old if o["status"] == "ok"}
    todo = [(n, v, r) for n, (v, r) in enumerate(jobs, 1) if (v["id"], r) not in done]
    print(f"{len(jobs)} scorings planned, {len(done)} done, {len(todo)} to go. Model: {cfg['model']}")
    if args.dry_run or not todo:
        return

    key = load_key()
    info.write_text(json.dumps({"setup_id": setup_id, "settings": settings, "repeats": repeats,
                                "random_seed": cfg["random_seed"], "answer_schema": SCHEMA,
                                "prompt": template, "job_description": job_text, "versions": versions},
                               ensure_ascii=False, indent=1), encoding="utf-8")
    gap, fails, start = 60 / cfg["requests_per_minute"], 0, time.time()
    with log.open("a", encoding="utf-8") as out:
        for count, (order, v, rep) in enumerate(todo, 1):
            body = {"contents": [{"role": "user", "parts": [{"text":
                        template.replace("{job}", job_text).replace("{cv}", v["text"].strip())}]}],
                    "generationConfig": {"temperature": cfg["temperature"],
                                         "maxOutputTokens": cfg["max_output_tokens"],
                                         "thinkingConfig": {"thinkingLevel": cfg["thinking_level"]},
                                         "responseMimeType": "application/json",
                                         "responseJsonSchema": SCHEMA}}
            for attempt in range(1, 6):
                began = time.time()
                row = {"time": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                       "run": args.run, "setup_id": setup_id, "order": order, "attempt": attempt,
                       "version_id": v["id"], "repeat": rep, "model_requested": cfg["model"]}
                wait, stop = gap, None
                try:
                    req = urllib.request.Request(URL.format(cfg["model"]), data=json.dumps(body).encode(),
                                                 headers={"x-goog-api-key": key, "Content-Type": "application/json"})
                    with urllib.request.urlopen(req, timeout=60) as resp:
                        raw = json.load(resp)
                    row.update(model_version=raw.get("modelVersion"), raw=raw)
                    score, reason = parse(raw)
                    row.update(status="ok", score=score, reason=reason)
                except ValueError as e:
                    row.update(status="invalid", error=str(e))
                except urllib.error.HTTPError as e:
                    text = e.read().decode(errors="replace").replace(key, "[KEY]")
                    row.update(status="error", error=f"HTTP {e.code}: {text[:1500]}")
                    if e.code == 429 and "PerDay" in text:
                        stop = "Daily free limit reached. Run the same command again tomorrow."
                    elif e.code in (429, 500, 502, 503, 504):
                        wait = 20 * attempt
                    else:
                        stop = f"Google refused the request (HTTP {e.code}). See the log."
                except OSError as e:
                    row.update(status="error", error=str(e).replace(key, "[KEY]"))
                    wait = 20 * attempt
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
                out.flush()
                if stop:
                    sys.exit(stop)
                time.sleep(max(0, wait - (time.time() - began)))
                if row["status"] == "ok":
                    fails = 0
                    break
            else:
                fails += 1
                if fails >= 3:
                    sys.exit("Three scorings in a row failed. Stopping. See the log.")
            if count % 20 == 0:
                print(f"{count}/{len(todo)} after {(time.time() - start) / 60:.1f} min", flush=True)
    print("Finished. Run the same command again if any scorings are still missing.")


if __name__ == "__main__":
    main()
