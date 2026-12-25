# Test all six solutions of 672 on the examples plus random cases; they must all agree.
# Run: python3 solutions/p672/test_p672.py
import random, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLES = [((1, 1), 2), ((2, 1), 3), ((3, 1), 4)]


def reference(n, presses):
    """independent check: press by press, keep the set of reachable statuses of all n bulbs (BFS by level)"""
    masks = [0, 0, 0, 0]
    for j in range(n):
        label = j + 1
        masks[0] |= 1 << j
        if label % 2 == 0: masks[1] |= 1 << j
        if label % 2 == 1: masks[2] |= 1 << j
        if label % 3 == 1: masks[3] |= 1 << j
    level = {0}
    for _ in range(presses):
        level = {s ^ m for s in level for m in masks}
    return len(level)


def small_cases():
    random.seed(672)
    out = [c for c, _ in EXAMPLES]
    out += [(n, p) for n in range(1, 9) for p in range(0, 6)]            # every tiny case
    out += [(random.randint(1, 12), random.randint(0, 5)) for _ in range(400)]
    return out


def big_cases():
    random.seed(6720)
    out = [(n, p) for n in range(1, 13) for p in range(0, 13)]
    out += [(1000, 1000), (1000, 0), (1, 1000), (2, 999), (3, 2), (6, 2)]
    out += [(random.randint(1, 1000), random.randint(0, 1000)) for _ in range(300)]
    return out


def encode(cs):
    return "\n".join([str(len(cs))] + [f"{n} {p}" for n, p in cs]) + "\n"


def run(cmd, inp):
    return [int(l) for l in subprocess.run(cmd, input=inp, capture_output=True, text=True, check=True).stdout.split()]


def main():
    for (c, want) in EXAMPLES:
        assert reference(*c) == want, (c, want)
    build = Path(tempfile.mkdtemp())
    runs = {}
    for name in ["brute.py", "optimal.py"]:
        runs[name] = [sys.executable, str(HERE / name)]
    for name in ["Brute", "Optimal"]:
        d = build / name; d.mkdir()
        subprocess.run(["javac", "-d", str(d), str(HERE / f"{name}.java")], check=True)
        runs[f"{name}.java"] = ["java", "-cp", str(d), name]
    for name in ["brute", "optimal"]:
        exe = build / f"{name}_cpp"
        subprocess.run(["g++", "-std=c++17", "-O2", "-o", str(exe), str(HERE / f"{name}.cpp")], check=True)
        runs[f"{name}.cpp"] = [str(exe)]
    cs = small_cases()
    ref = [reference(*c) for c in cs]
    for k, cmd in runs.items():
        got = run(cmd, encode(cs))
        bad = [i for i, (x, y) in enumerate(zip(ref, got)) if x != y]
        assert not bad and len(got) == len(ref), f"{k} disagrees on {cs[bad[0]] if bad else 'length'}"
        print(f"ok  {k:14s} {len(got)} cases")
    big = big_cases()
    ref = [reference(*c) for c in big]
    for k in ["optimal.py", "Optimal.java", "optimal.cpp"]:
        got = run(runs[k], encode(big))
        assert got == ref, f"{k} wrong on big cases"
        print(f"ok  {k:14s} {len(big)} big cases (n, presses up to 1000)")
    print("all six solutions agree")


if __name__ == "__main__":
    main()
