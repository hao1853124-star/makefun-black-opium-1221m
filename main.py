"""Publish the kitchen-perfumery recipe text after sanity checks."""
import os
import pathlib

BASE = pathlib.Path(__file__).parent.resolve()
CHAR_CAP = 1000
REQUIRED = ("coffee", "vanilla", "Macerate", "Patch test")


def recipe_text():
    body = (BASE / "entry.txt").read_text(encoding="utf-8").strip()
    if not body:
        raise ValueError("recipe is blank")
    if len(body) > CHAR_CAP:
        raise ValueError(f"recipe is {len(body)} chars, over {CHAR_CAP}")
    missing = [word for word in REQUIRED if word not in body]
    if missing:
        raise ValueError(f"recipe is missing sections: {missing}")
    return body


def write_out(body):
    target_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    out = target_dir / "entry.txt"
    out.write_text(body + "\n", encoding="utf-8")
    if out.read_text(encoding="utf-8").strip() != body:
        raise RuntimeError("output recipe differs from the source")
    return out


def run():
    body = recipe_text()
    path = write_out(body)
    print(path, len(body), "chars")


if __name__ == "__main__":
    run()
