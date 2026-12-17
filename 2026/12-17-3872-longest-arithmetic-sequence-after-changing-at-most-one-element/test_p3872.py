# Test all six solutions of 3872 on the examples plus random cases; they must all agree.
# Run: python3 solutions/p3872/test_p3872.py
import random, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLES = [([9, 7, 5, 10, 1], 5),
            ([1, 2, 6, 7], 3),
            # the example animated in the Short
            ([8, 1, 3, 5, 2, 9, 11, 13], 7)]


def run_len(a):
    """longest arithmetic subarray, checked directly from the definition"""
    n = len(a)
    return max(j - i + 1 for i in range(n) for j in range(i, n)
               if len({a[k + 1] - a[k] for k in range(i, j)}) <= 1)


def super_brute(nums):
    """independent check: replace each element with EVERY integer that could matter"""
    lo, hi = min(nums), max(nums)
    span = hi - lo + 1
    best = run_len(nums)
    for i in range(len(nums)):
        for v in range(lo - span, hi + span + 1):
            best = max(best, run_len(nums[:i] + [v] + nums[i + 1:]))
    return best


def cases():
    random.seed(7)
    out = [a for a, _ in EXAMPLES]
    for _ in range(2000):  # fully random
        n = random.randint(4, 8)
        hi = random.choice([2, 3, 6, 12])
        out.append([random.randint(1, hi) for _ in range(n)])
    for _ in range(1500):  # arithmetic pieces with one or two broken spots
        n = random.randint(4, 9)
        d = random.randint(-2, 2)
        a = [20 + d * i for i in range(n)]
        for _ in range(random.randint(0, 2)):
            a[random.randrange(n)] = random.randint(1, 30)
        out.append(a)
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
