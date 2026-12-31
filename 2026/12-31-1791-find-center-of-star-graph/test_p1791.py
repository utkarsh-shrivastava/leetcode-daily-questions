# Test all six solutions of 1791 on the examples plus random cases; they must all agree.
# Run: python3 solutions/p1791/test_p1791.py
import random, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
STAR = [[1, 4], [4, 2], [3, 4], [5, 4], [4, 6]]  # the Short's example
EXAMPLES = [([[1, 2], [2, 3], [4, 2]], 2), ([[1, 2], [5, 1], [1, 3], [1, 4]], 1), (STAR, 4)]


def reference(edges):
    """independent check: the one node that is in every single edge"""
    common = set(edges[0])
    for e in edges[1:]:
        common &= set(e)
    assert len(common) == 1
    return str(common.pop())


def cases():
    random.seed(1791)
    out = [c for c, _ in EXAMPLES]
    for top_n in (3, 6, 40):
        for _ in range(1500):
            n = random.randint(3, top_n)
            center = random.randint(1, n)
            edges = [random.sample([center, x], 2) for x in range(1, n + 1) if x != center]  # either way round
            random.shuffle(edges)
            out.append(edges)
    return out


def encode(cs):
    return "\n".join([str(len(cs))] + [" ".join(f"{u} {v}" for u, v in e) for e in cs]) + "\n"


def run(cmd, inp):
    return subprocess.run(cmd, input=inp, capture_output=True, text=True, check=True).stdout.split("\n")[:-1]


def main():
    for (c, want) in EXAMPLES:
        assert reference(c) == str(want), (c, want)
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
