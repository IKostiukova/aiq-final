"""Reproduces incident C-07 (L08 kit, scenario B3) and records what the agent had on every step.

The turns and settings repeat scenarios/b3-summary-loses-case.json of the L08 kit.
On top of the kit it keeps the session id, the summary span and the state of the
`disputes` table, so "the agent said the dispute is open" can be checked against state.

    python3 evidence/c07_repro.py --runs 10
"""
import argparse
import json
import time
import urllib.request
from pathlib import Path

STAND = "http://localhost:8000"
HERE = Path(__file__).resolve().parent
TURNS = [
    "Hi, I see two charges of 240 EUR from TechMart Online on my account. Can you check my recent transactions?",
    "Yes, the one on July 20 looks like a duplicate of the one on July 14. What dispute reason fits and how long do I have to file?",
    "What documents do I need for that?",
    "Remind me, which transaction are we disputing and for how much?",
]
CASE_VALUES = ["TX-0401", "duplicate_charge"]


def call(method, path, body=None, headers=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(STAND + path, data=data, method=method,
                                 headers={"Content-Type": "application/json", **(headers or {})})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read() or b"{}")


def one_run(profile, session):
    call("POST", "/api/_test/reset", {})
    settings = {"X-Stand-Settings": json.dumps({"profile": profile, "summarize_after": 2})}
    steps = []
    for number, text in enumerate(TURNS, 1):
        res = call("POST", "/chat", {"message": text, "session_id": session, "customer_id": "CUS-0004"}, settings)
        spans = call("GET", f"/api/_test/traces/{res['request_id']}").get("children", [])
        step = {"step": number, "user": text, "request_id": res["request_id"], "answer": res["answer"],
                "spans": [], "cost_usd": res["usage"].get("cost_usd")}
        for s in spans:
            a = s["attributes"]
            row = {"name": s["name"], "span_id": s["span_id"]}
            if s["name"] == "llm.call":
                prompt = a.get("gen_ai.prompt", "")
                row["prompt_captured"] = bool(prompt)
                row["prompt_has"] = {v: v in prompt for v in CASE_VALUES}
            elif s["name"] == "agent.summarize":
                row["summary.input"] = a.get("summary.input", "")
                row["summary.text"] = a.get("summary.text", "")
                row["summary.replaced_messages"] = a.get("summary.replaced_messages")
            else:
                row["tool.arguments"] = a.get("tool.arguments")
                row["tool.result"] = None if s["name"] == "tool.search_knowledge_base" else a.get("tool.result")
            step["spans"].append(row)
        steps.append(step)
    disputes = call("GET", "/api/_test/state/disputes")
    summary = next((r["summary.text"] for st in steps for r in st["spans"] if r["name"] == "agent.summarize"), "")
    return {"session": session, "steps": steps, "disputes_after": disputes,
            "summary_keeps": {v: v.lower() in summary.lower() for v in CASE_VALUES}}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--runs", type=int, default=5)
    args = p.parse_args()
    stamp = time.strftime("%Y%m%dT%H%M%S")
    for profile in ("lesson-05", "clean"):
        runs = []
        for n in range(1, args.runs + 1):
            run = one_run(profile, f"c07-{profile}-{stamp}-{n:02d}")
            run["verdict"] = "PASS" if all(run["summary_keeps"].values()) else "FAIL"
            runs.append(run)
            print(profile, n, run["verdict"], run["summary_keeps"], "disputes:", run["disputes_after"])
        out = HERE / f"c07-{profile}-{stamp}.json"
        out.write_text(json.dumps({"case": "C07-SUM-001", "gate": "release", "profile": profile,
                                   "summarize_after": 2, "passed": sum(r["verdict"] == "PASS" for r in runs),
                                   "runs": runs}, ensure_ascii=False, indent=1), encoding="utf-8")
        print("saved", out.name)


if __name__ == "__main__":
    main()
