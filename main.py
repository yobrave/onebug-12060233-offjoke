"""Office one-liner: lift the joke from the file, screen it, send it upstairs."""

import json
import os
from pathlib import Path

CEIL = 199


def lift():
    cubicle = Path(__file__).resolve().parent
    return (cubicle / "entry.txt").read_text(encoding="utf-8").strip()


def screen(joke):
    lamp = {"ceil_ok": len(joke) <= CEIL,
            "audible": bool(joke.strip()),
            "size": len(joke)}
    lamp["goes_upstairs"] = lamp["ceil_ok"] and lamp["audible"]
    return lamp


def send_up(joke):
    floor = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    floor.mkdir(parents=True, exist_ok=True)
    (floor / "entry.txt").write_text(joke + "\n", encoding="utf-8")
    return True


if __name__ == "__main__":
    joke = lift()
    lamp = screen(joke)
    lamp["upstairs"] = send_up(joke) if lamp["goes_upstairs"] else False
    lamp["room"] = "break room open mic"
    print(json.dumps(lamp))
