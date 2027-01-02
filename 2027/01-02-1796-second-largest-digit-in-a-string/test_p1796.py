# Test all six solutions of 1796 on the examples plus random cases; they must all agree.
# Run: python3 solutions/p1796/test_p1796.py
import random, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
SHORT = "k4b9f69a2"  # the Short's example
EXAMPLES = [("dfa12321afd", 2), ("abc1111", -1), (SHORT, 6)]


def reference(s):
    """independent check: the distinct digits, sorted; the one before the last"""
    d = sorted({int(c) for c in s if c in "0123456789"})
    return d[-2] if len(d) >= 2 else -1


def cases():
    random.seed(1796)
    out = [c for c, _ in EXAMPLES] + ["a", "0", "00", "01", "10", "9" * 500, "z" * 500, "0123456789", "9876543210"]
    for letters, top_n in [("ab01", 6), ("abc0123456789", 12), ("abcdefghijklmnopqrstuvwxyz0123456789", 500)]:
        for _ in range(1500):
            out.append("".join(random.choices(letters, k=random.randint(1, top_n))))
    return out


def encode(cs):
    return "\n".join([str(len(cs))] + cs) + "\n"


def run(cmd, inp):
    return subprocess.run(cmd, input=inp, capture_output=True, text=True, check=True).stdout.split("\n")[:-1]


def main():
    for (c, want) in EXAMPLES:
        assert reference(c) == want, (c, want)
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
    ref = [str(reference(c)) for c in cs]
    for k, cmd in runs.items():
        got = run(cmd, encode(cs))
        bad = [i for i, (x, y) in enumerate(zip(ref, got)) if x != y]
        assert not bad and len(got) == len(ref), f"{k} disagrees on {cs[bad[0]] if bad else 'length'}"
        print(f"ok  {k:14s} {len(got)} cases")
    print("all six solutions agree")


if __name__ == "__main__":
    main()
