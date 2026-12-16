# Test all six solutions of 3738 on the examples plus random cases; they must all agree.
# Run: python3 solutions/p3738/test_p3738.py
import random, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLES = [([1, 2, 3, 1, 2], 4),
            ([2, 2, 2, 2, 2], 5),
            ([7], 1),
            # the example animated in the Short
            ([1, 2, 5, 3, 4, 6, 2], 6)]


def run_len(a):
    best = cur = 1
    for i in range(1, len(a)):
        cur = cur + 1 if a[i] >= a[i - 1] else 1
        best = max(best, cur)
    return best


def super_brute(nums):
    """independent check: replace each element with EVERY candidate value (all values, +-1, and extremes)"""
    vals = set(nums) | {v + d for v in nums for d in (-1, 1)} | {-10**10, 10**10}
    best = run_len(nums)
    for i in range(len(nums)):
        for v in vals:
            a = nums[:]; a[i] = v
            best = max(best, run_len(a))
    return best


def cases():
    random.seed(7)
    out = [a for a, _ in EXAMPLES]
    for _ in range(3000):
        n = random.randint(1, 9)
        hi = random.choice([1, 3, 6, 20])
        out.append([random.randint(-hi, hi) for _ in range(n)])
    for _ in range(50):  # big values
        out.append([random.randint(-10**9, 10**9) for _ in range(random.randint(1, 9))])
    return out


def encode(cs):
    s = [str(len(cs))]
    for a in cs:
        s.append(str(len(a)))
        s.append(" ".join(map(str, a)))
    return "\n".join(s) + "\n"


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
    results = {k: [int(l) for l in subprocess.run(v, input=inp, capture_output=True, text=True, check=True).stdout.split()] for k, v in runs.items()}
    ref = [super_brute(a) for a in cs]
    for (a, want), got in zip(EXAMPLES, ref):
        assert got == want, (a, want, got)
    for k, v in results.items():
        bad = [i for i, (x, y) in enumerate(zip(ref, v)) if x != y]
        assert not bad and len(v) == len(ref), f"{k} disagrees on case {bad[:1]}: {cs[bad[0]] if bad else 'length'}"
        print(f"ok  {k:14s} {len(v)} cases")
    print("all six solutions agree")


if __name__ == "__main__":
    main()
