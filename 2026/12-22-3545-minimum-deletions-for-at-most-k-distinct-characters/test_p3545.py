# Test all six solutions of 3545 on the examples plus random cases; they must all agree.
# Run: python3 solutions/p3545/test_p3545.py
import random, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLES = [(("abc", 2), 1), (("aabb", 2), 0), (("yyyzz", 1), 2), (("dabdbcadbd", 2), 3)]


def reference(case):
    """independent check: try every subset of the alphabet's letters present, via itertools"""
    from itertools import combinations
    s, k = case
    letters = sorted(set(s))
    best = len(s)
    for r in range(0, min(k, len(letters)) + 1):
        for keep in combinations(letters, r):
            best = min(best, sum(c not in keep for c in s))
    return best


def cases():
    random.seed(3545)
    out = [c for c, _ in EXAMPLES]
    out += [("a", 1), ("a" * 16, 16), ("abcdefghijklmnop", 1), ("abcdefghijklmnop", 16), ("zz", 1)]
    for _ in range(4000):
        n = random.randint(1, 16)
        alpha = random.choice(["ab", "abc", "abcde", "abcdefgh", "abcdefghijklmnopqrstuvwxyz"])
        s = "".join(random.choice(alpha) for _ in range(n))
        out.append((s, random.randint(1, 16)))
    return out


def encode(cs):
    lines = [str(len(cs))]
    for s, k in cs:
        lines.append(f"{s} {k}")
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
