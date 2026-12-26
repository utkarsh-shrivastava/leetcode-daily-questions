# Test all six solutions of 3842 on the examples plus random cases; they must all agree.
# Run: python3 solutions/p3842/test_p3842.py
import random, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLES = [([10, 30, 20, 10], [20, 30]), ([100, 100], []), ([40, 10, 30, 10, 20, 40, 10], [10, 20, 30])]


def reference(bulbs):
    """independent check: really flip 100 switches one by one"""
    state = [False] * 101
    for b in bulbs:
        state[b] = not state[b]
    return [i for i in range(1, 101) if state[i]]


def cases():
    random.seed(3842)
    out = [c for c, _ in EXAMPLES] + [[1], [100], [1] * 100, [7] * 99, list(range(1, 101)), list(range(100, 0, -1))]
    out += [[random.randint(1, 5) for _ in range(random.randint(1, 10))] for _ in range(2000)]     # many repeats
    out += [[random.randint(1, 100) for _ in range(random.randint(1, 100))] for _ in range(2000)]  # full range
    return out


def encode(cs):
    return "\n".join([str(len(cs))] + [" ".join(map(str, [len(c)] + c)) for c in cs]) + "\n"


def run(cmd, inp):
    out = subprocess.run(cmd, input=inp, capture_output=True, text=True, check=True).stdout
    return [[int(x) for x in line.split()] for line in out.split("\n")[:-1]]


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
