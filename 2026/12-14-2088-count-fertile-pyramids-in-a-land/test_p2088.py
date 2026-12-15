# Test all six solutions of 2088 on the examples plus random cases; they must all agree.
# Run: python3 solutions/p2088/test_p2088.py
import random, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLES = [([[0, 1, 1, 0], [1, 1, 1, 1]], 2), ([[1, 1, 1], [1, 1, 1]], 2),
            ([[1, 1, 1, 1, 0], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [0, 1, 0, 0, 1]], 13)]


def cases():
    random.seed(7)
    out = [g for g, _ in EXAMPLES]
    for _ in range(3000):
        m, n, p = random.randint(1, 7), random.randint(1, 7), random.random()
        out.append([[1 if random.random() < p else 0 for _ in range(n)] for _ in range(m)])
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
    results = {k: subprocess.run(v, input=inp, capture_output=True, text=True, check=True).stdout.split() for k, v in runs.items()}
    ref = results["brute.py"]
    assert len(ref) == len(cs)
    for (g, want), got in zip(EXAMPLES, ref):
        assert int(got) == want, (g, want, got)
    for k, v in results.items():
        bad = [i for i, (a, b) in enumerate(zip(ref, v)) if a != b]
        assert not bad and len(v) == len(ref), f"{k} disagrees on case {bad[:1]}: {cs[bad[0]] if bad else 'length'}"
        print(f"ok  {k:14s} {len(v)} cases")
    print("all six solutions agree")


if __name__ == "__main__":
    main()
