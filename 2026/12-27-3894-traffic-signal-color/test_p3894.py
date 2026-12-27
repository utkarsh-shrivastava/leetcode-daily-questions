# Test all six solutions of 3894 on the examples, every allowed timer and random cases; they must all agree.
# Run: python3 solutions/p3894/test_p3894.py
import random, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLES = [(60, "Red"), (5, "Invalid"), (0, "Green"), (30, "Orange"), (31, "Red"), (90, "Red"), (91, "Invalid")]


def reference(timer):
    """independent check: look the timer up in a table built from the rules"""
    table = {0: "Green", 30: "Orange", **dict.fromkeys(range(31, 91), "Red")}
    return table.get(timer, "Invalid")


def cases():
    random.seed(3894)
    out = [c for c, _ in EXAMPLES] + list(range(0, 1001))        # every timer the problem allows
    out += [random.randint(0, 120) for _ in range(2000)]         # extra ones around the edges, in random order
    return out


def encode(cs):
    return "\n".join(map(str, [len(cs)] + cs)) + "\n"


def run(cmd, inp):
    return subprocess.run(cmd, input=inp, capture_output=True, text=True, check=True).stdout.split()


def main():
    for (c, want) in EXAMPLES:
        assert reference(c) == want, (c, want)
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
    cs = cases()
    ref = [reference(c) for c in cs]
    for k, cmd in runs.items():
        got = run(cmd, encode(cs))
        bad = [i for i, (x, y) in enumerate(zip(ref, got)) if x != y]
        assert not bad and len(got) == len(ref), f"{k} disagrees on {cs[bad[0]] if bad else 'length'}"
        print(f"ok  {k:14s} {len(got)} cases")
    print("all six solutions agree")


if __name__ == "__main__":
    main()
