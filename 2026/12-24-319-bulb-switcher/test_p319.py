# Test all six solutions of 319 on the examples plus random cases; they must all agree.
# Run: python3 solutions/p319/test_p319.py
import random, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLES = [(3, 1), (0, 0), (1, 1)]


def reference(n):
    """independent check: a bulb is on iff it has an odd number of divisors (counted directly)"""
    return sum(1 for k in range(1, n + 1) if sum(1 for d in range(1, k + 1) if k % d == 0) % 2 == 1)


def cases():
    random.seed(319)
    out = [n for n, _ in EXAMPLES]
    out += list(range(0, 201))                     # every small n, incl. squares and square-1
    out += [random.randint(0, 600) for _ in range(2000)]
    return out


def encode(cs):
    return "\n".join([str(len(cs))] + [str(n) for n in cs]) + "\n"


def run_all(runs, inp):
    return {k: [int(l) for l in subprocess.run(v, input=inp, capture_output=True, text=True, check=True).stdout.split()] for k, v in runs.items()}


def main():
    cs = cases(); inp = encode(cs)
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
    results = run_all(runs, inp)
    cache = {}
    ref = [cache.setdefault(n, reference(n)) for n in cs]
    for (n, want) in EXAMPLES:
        assert reference(n) == want, (n, want)
    print(f"reference: {len(ref)} cases")
    for k, v in results.items():
        bad = [i for i, (x, y) in enumerate(zip(ref, v)) if x != y]
        assert not bad and len(v) == len(ref), f"{k} disagrees on case {bad[:1]}: {cs[bad[0]] if bad else 'length'}"
        print(f"ok  {k:14s} {len(v)} cases")
    # the optimal ones also on huge n (up to 10^9), against Python's exact isqrt
    import math
    big = [10**9, 10**9 - 1, 999950884, 999950883, 2**31 - 1 if 2**31 - 1 <= 10**9 else 10**9] + [random.randint(0, 10**9) for _ in range(3000)]
    big += [r * r for r in range(31600, 31623)] + [r * r - 1 for r in range(31600, 31623)]
    want = [math.isqrt(n) for n in big]
    for k in ["Optimal.java", "optimal.cpp"]:
        got = run_all({k: runs[k]}, encode(big))[k]
        assert got == want, f"{k} wrong on big n"
        print(f"ok  {k:14s} {len(big)} big cases (n up to 10^9)")
    print("all six solutions agree")


if __name__ == "__main__":
    main()
