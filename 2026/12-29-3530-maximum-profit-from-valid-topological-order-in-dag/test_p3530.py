# Test all six solutions of 3530 on the examples plus random cases; they must all agree.
# Run: python3 solutions/p3530/test_p3530.py
import random, subprocess, sys, tempfile
from itertools import permutations
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLES = [((2, [[0, 1]], [2, 3]), 8),
            ((3, [[0, 1], [0, 2]], [1, 6, 3]), 25),
            ((4, [[0, 1], [2, 3]], [4, 1, 3, 6]), 39)]  # the video's example


def reference(n, edges, score):
    """independent check: go through all permutations and keep the valid ones"""
    best = 0
    for order in permutations(range(n)):
        pos = {v: i + 1 for i, v in enumerate(order)}
        if all(pos[u] < pos[v] for u, v in edges):
            best = max(best, sum(score[v] * pos[v] for v in order))
    return best


def cases():
    random.seed(7)
    out = [c for c, _ in EXAMPLES]
    for _ in range(3000):
        n = random.choice([1, 2, 3, 4, 5, 5, 6, 6])
        density = random.choice([0, 0.2, 0.4, 0.7, 1])
        order = random.sample(range(n), n)               # a hidden valid order, so there is never a cycle
        edges = [[order[i], order[j]] for i in range(n) for j in range(i + 1, n) if random.random() < density]
        random.shuffle(edges)
        hi = random.choice([3, 10, 100000])
        out.append((n, edges, [random.randint(1, hi) for _ in range(n)]))
    return out


def encode(cs):
    s = [str(len(cs))]
    for n, edges, score in cs:
        s.append(f"{n} {len(edges)}")
        s.append(" ".join(map(str, score)))
        s += [f"{u} {v}" for u, v in edges]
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
