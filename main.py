# Best One Line of Python — entry program.
#
# Writes exactly one line of Python to /output/entry.txt (or to the
# directory $MAKEFUN_OUTPUT_DIR names). Python standard library only,
# no network, and the same bytes on every run.
#
# The line is a whole Unix-style tool in one breath: it reads words
# from standard input, counts them, and prints each word with its
# count, most frequent first — `sort | uniq -c | sort -nr` without
# leaving Python. A reader can pipe any text through it and get a
# ranked word-frequency table back.
LINE = "import collections;print('\\n'.join(f'{c} {w}' for w,c in sorted(collections.Counter(open(0).read().split()).items(),key=lambda x:-x[1])))"

import os


def check_gate(text: str) -> int:
    # The sealed gate: UTF-8 text of 1 to 500 characters, not only
    # whitespace, and a single line — the entry is one line of Python.
    chars = len(text)
    if chars < 1 or chars > 500:
        raise ValueError(f"entry.txt must be 1..500 characters, got {chars}")
    if text.strip() == "":
        raise ValueError("entry.txt must not be only whitespace")
    if "\r" in text or "\n" in text:
        raise ValueError("entry.txt must be a single line")
    return chars


def check_runs(text: str) -> None:
    # The judge weighs "would run as written": the line must be valid
    # Python and do what it appears to do. compile() proves the syntax;
    # the local runs below prove the behaviour.
    compile(text, "<entry>", "exec")


def check_behaviour(text: str) -> None:
    # Run the line itself on a small sample and check the ranked
    # table it prints: three dogs, two cats, one bird, most frequent
    # first. A line that only looks runnable would fail here.
    import subprocess
    import sys

    sample = "dog cat dog bird cat dog\n"
    expected = "3 dog\n2 cat\n1 bird\n"
    proc = subprocess.run(
        [sys.executable, "-c", text],
        input=sample,
        capture_output=True,
        text=True,
        timeout=30,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"entry line failed to run: {proc.stderr.strip()}")
    if proc.stdout != expected:
        raise RuntimeError(
            f"entry line output mismatch: got {proc.stdout!r}, want {expected!r}"
        )


chars = check_gate(LINE)
check_runs(LINE)
check_behaviour(LINE)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(f"wrote entry.txt ({chars} characters)")
