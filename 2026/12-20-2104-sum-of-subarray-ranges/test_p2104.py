# Test all six solutions of 2104 on the examples plus random cases; they must all agree.
# Run: python3 solutions/p2104/test_p2104.py
import random, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLES = [([1, 2, 3], 4), ([1, 3, 3], 4), ([4, -2, -3, 4, 1], 59), ([3, 1, 2, 4], 13)]


def reference(nums):
    """independent check: list every subarray and take max(sub) - min(sub)"""
    n = len(nums)
    return sum(max(nums[i:j + 1]) - min(nums[i:j + 1]) for i in range(n) for j in range(i, n))


def cases():
    random.seed(2104)
    out = [c for c, _ in EXAMPLES]
    out += [[7], [5, 5, 5, 5], [10 ** 9, -10 ** 9] * 50, [-10 ** 9] * 30 + [10 ** 9] * 30]
    for _ in range(4000):
        n = random.randint(1, 12)
        lo, hi = random.choice([(0, 3), (-5, 5), (1, 9), (-10 ** 9, 10 ** 9)])
        out.append([random.randint(lo, hi) for _ in range(n)])
    return out


def encode(cs):
    lines = [str(len(cs))]
    for nums in cs:
        lines.append(str(len(nums)))
        lines.append(" ".join(map(str, nums)))
    return "\n".join(lines) + "\n"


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
    ref = [reference(c) for c in cs]
    for (c, want), got in zip(EXAMPLES, ref):
        assert got == want, (c, want, got)
    print(f"reference: {len(ref)} cases")
    for k, v in results.items():
        bad = [i for i, (x, y) in enumerate(zip(ref, v)) if x != y]
        assert not bad and len(v) == len(ref), f"{k} disagrees on case {bad[:1]}: {cs[bad[0]] if bad else 'length'}"
        print(f"ok  {k:14s} {len(v)} cases")
    print("all six solutions agree")


if __name__ == "__main__":
    main()
