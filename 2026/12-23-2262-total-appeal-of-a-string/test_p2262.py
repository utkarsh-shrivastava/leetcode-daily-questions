# Test all six solutions of 2262 on the examples plus random cases; they must all agree.
# Run: python3 solutions/p2262/test_p2262.py
import random, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLES = [("abbca", 28), ("code", 20)]


def reference(s):
    """independent check: literally build every substring and count len(set(...))"""
    return sum(len(set(s[i:j])) for i in range(len(s)) for j in range(i + 1, len(s) + 1))


def cases():
    random.seed(2262)
    out = [c for c, _ in EXAMPLES]
    out += ["a", "z" * 30, "abcdefghijklmnopqrstuvwxyz", "ab" * 15]
    for _ in range(4000):
        n = random.randint(1, 30)
        alpha = random.choice(["a", "ab", "abc", "abcde", "abcdefghijklmnopqrstuvwxyz"])
        out.append("".join(random.choice(alpha) for _ in range(n)))
    return out


def encode(cs):
    return "\n".join([str(len(cs))] + cs) + "\n"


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
