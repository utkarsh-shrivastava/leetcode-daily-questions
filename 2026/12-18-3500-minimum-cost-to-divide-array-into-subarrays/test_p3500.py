# Test all six solutions of 3500 on the examples plus random cases; they must all agree.
# Run: python3 solutions/p3500/test_p3500.py
import random, subprocess, sys, tempfile
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLES = [(([3, 1, 4], [4, 6, 6], 1), 110),
            (([4, 8, 5, 1, 14, 2, 2, 12, 1], [7, 2, 8, 4, 2, 2, 1, 1, 2], 7), 985)]


def reference(nums, cost, k):
    """independent check: DP that tracks the order i of each piece explicitly, straight from the formula"""
    n = len(nums)

    @lru_cache(None)
    def go(start, order):                                   # divide nums[start:], next piece is number `order`
        if start == n:
            return 0
        best = None
        for r in range(start, n):
            c = (sum(nums[:r + 1]) + k * order) * sum(cost[start:r + 1]) + go(r + 1, order + 1)
            best = c if best is None else min(best, c)
        return best
    return go(0, 1)


def cases():
    random.seed(7)
    out = [c for c, _ in EXAMPLES]
    for _ in range(3000):
        n = random.randint(1, 10)
        hi = random.choice([3, 10, 1000])
        out.append(([random.randint(1, hi) for _ in range(n)],
                    [random.randint(1, hi) for _ in range(n)],
                    random.choice([1, random.randint(1, 20), 1000])))
    return out


def encode(cs):
    s = [str(len(cs))]
    for nums, cost, k in cs:
        s.append(f"{len(nums)} {k}")
        s.append(" ".join(map(str, nums)))
        s.append(" ".join(map(str, cost)))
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
    ref = [reference(*c) for c in cs]
    for (c, want), got in zip(EXAMPLES, ref):
        assert got == want, (c, want, got)
    for k, v in results.items():
        bad = [i for i, (x, y) in enumerate(zip(ref, v)) if x != y]
        assert not bad and len(v) == len(ref), f"{k} disagrees on case {bad[:1]}: {cs[bad[0]] if bad else 'length'}"
        print(f"ok  {k:14s} {len(v)} cases")
    print("all six solutions agree")


if __name__ == "__main__":
    main()
