# Test all six solutions of 1992 on the examples plus random cases; they must all agree.
# Run: python3 solutions/p1992/test_p1992.py
import random, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLES = [([[1, 0, 0], [0, 1, 1], [0, 1, 1]], [[0, 0, 0, 0], [1, 1, 2, 2]]),
            ([[1, 1], [1, 1]], [[0, 0, 1, 1]]),
            ([[0]], []),
            # the example animated in the Short
            ([[1, 1, 0, 0, 1, 0], [1, 1, 0, 0, 1, 0], [0, 0, 0, 0, 1, 0], [1, 1, 1, 0, 0, 0], [1, 1, 1, 0, 1, 1]],
             [[0, 0, 1, 1], [0, 4, 2, 4], [3, 0, 4, 2], [4, 4, 4, 5]])]


def random_land(m, n):
    """valid input: non-touching (4-directionally) rectangles of farmland"""
    g = [[0] * n for _ in range(m)]
    for _ in range(random.randint(0, 8)):
        r1, c1 = random.randrange(m), random.randrange(n)
        r2, c2 = random.randint(r1, min(m - 1, r1 + 3)), random.randint(c1, min(n - 1, c1 + 3))
        cells = [(i, j) for i in range(r1, r2 + 1) for j in range(c1, c2 + 1)]
        near = cells + [(i + di, j + dj) for i, j in cells for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        if all(not (0 <= i < m and 0 <= j < n) or g[i][j] == 0 for i, j in near):
            for i, j in cells: g[i][j] = 1
    return g


def cases():
    random.seed(7)
    out = [g for g, _ in EXAMPLES]
    for _ in range(3000):
        out.append(random_land(random.randint(1, 8), random.randint(1, 8)))
    return out


def encode(cs):
    s = [str(len(cs))]
    for g in cs:
        s.append(f"{len(g)} {len(g[0])}")
        s += [" ".join(map(str, r)) for r in g]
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
    def parse(line):  # "k r1 c1 r2 c2 ..." -> sorted list of groups (any order is allowed)
        x = list(map(int, line.split()))
        return sorted(x[1 + 4 * i:5 + 4 * i] for i in range(x[0]))
    results = {k: [parse(l) for l in subprocess.run(v, input=inp, capture_output=True, text=True, check=True).stdout.strip('\n').split('\n')] for k, v in runs.items()}
    ref = results["brute.py"]
    assert len(ref) == len(cs)
    for (g, want), got in zip(EXAMPLES, ref):
        assert got == sorted(want), (g, want, got)
    for k, v in results.items():
        bad = [i for i, (a, b) in enumerate(zip(ref, v)) if a != b]
        assert not bad and len(v) == len(ref), f"{k} disagrees on case {bad[:1]}: {cs[bad[0]] if bad else 'length'}"
        print(f"ok  {k:14s} {len(v)} cases")
    print("all six solutions agree")


if __name__ == "__main__":
    main()
