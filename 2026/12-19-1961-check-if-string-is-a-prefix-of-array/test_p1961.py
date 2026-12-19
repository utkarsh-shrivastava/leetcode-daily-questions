# Test all six solutions of 1961 on the examples plus random cases; they must all agree.
# Run: python3 solutions/p1961/test_p1961.py
import random, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLES = [(("iloveleetcode", ["i", "love", "leetcode", "apples"]), True),
            (("iloveleetcode", ["apples", "i", "love", "leetcode"]), False)]


def reference(s, words):
    """independent check: is s one of the n prefix strings, built with join"""
    return any("".join(words[:k]) == s for k in range(1, len(words) + 1))


def cases():
    random.seed(19)
    out = [c for c, _ in EXAMPLES]
    for _ in range(4000):
        alpha = random.choice(["a", "ab", "abc", "abcdefghijklmnopqrstuvwxyz"])
        n = random.randint(1, 8)
        words = ["".join(random.choice(alpha) for _ in range(random.randint(1, 4))) for _ in range(n)]
        kind = random.random()
        if kind < 0.4:                                       # an exact prefix string
            s = "".join(words[:random.randint(1, n)])
        elif kind < 0.6:                                     # a prefix string cut short mid-word
            full = "".join(words[:random.randint(1, n)])
            s = full[:random.randint(1, len(full))]
        elif kind < 0.8:                                     # a prefix string with extra letters
            s = "".join(words[:random.randint(1, n)]) + "".join(random.choice(alpha) for _ in range(random.randint(1, 3)))
        else:                                                # random
            s = "".join(random.choice(alpha) for _ in range(random.randint(1, 12)))
        out.append((s, words))
    return out


def encode(cs):
    lines = [str(len(cs))]
    for s, words in cs:
        lines.append(f"{s} {len(words)}")
        lines.append(" ".join(words))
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
    results = {k: [l == "true" for l in subprocess.run(v, input=inp, capture_output=True, text=True, check=True).stdout.split()] for k, v in runs.items()}
    ref = [reference(*c) for c in cs]
    for (c, want), got in zip(EXAMPLES, ref):
        assert got == want, (c, want, got)
    print(f"reference: {sum(ref)} true / {len(ref) - sum(ref)} false")
    for k, v in results.items():
        bad = [i for i, (x, y) in enumerate(zip(ref, v)) if x != y]
        assert not bad and len(v) == len(ref), f"{k} disagrees on case {bad[:1]}: {cs[bad[0]] if bad else 'length'}"
        print(f"ok  {k:14s} {len(v)} cases")
    print("all six solutions agree")


if __name__ == "__main__":
    main()
