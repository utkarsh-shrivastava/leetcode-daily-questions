# Test all six solutions of 278 on the examples plus random cases; they must all agree.
# Run: python3 solutions/p278/test_p278.py
import random, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
MAX = 2**31 - 1
EXAMPLES = [((5, 4), 4), ((1, 1), 1), ((8, 6), 6)]  # the last one is the Short's example


def small_cases():
    """every (n, bad) with n up to 60, plus random ones up to 2,000: brute force can do these"""
    random.seed(278)
    out = [c for c, _ in EXAMPLES] + [(n, b) for n in range(1, 61) for b in range(1, n + 1)]
    for _ in range(2000):
        n = random.randint(1, 2000)
        out.append((n, random.randint(1, n)))
    return out


def big_cases():
    """near the limit, where low + high would overflow an int: optimal solutions only"""
    out = [(MAX, 1), (MAX, 2), (MAX, MAX - 1), (MAX, MAX), (MAX, 2**30), (MAX - 1, MAX - 1)]
    for _ in range(2000):
        n = random.randint(2**30, MAX)
        out.append((n, random.randint(1, n)))
    return out


def encode(cs):
    return "\n".join([str(len(cs))] + [f"{n} {b}" for n, b in cs]) + "\n"


def run(cmd, inp):
    return subprocess.run(cmd, input=inp, capture_output=True, text=True, check=True).stdout.split("\n")[:-1]


def main():
    for (c, want) in EXAMPLES:
        assert c[1] == want, (c, want)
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
    small, big = small_cases(), big_cases()
    for k, cmd in runs.items():
        cs = small + big if k.lower().startswith("optimal") else small
        got = run(cmd, encode(cs))
        bad = [c for c, g in zip(cs, got) if str(c[1]) != g]  # the right answer is the hidden "bad" itself
        assert not bad and len(got) == len(cs), f"{k} disagrees on {bad[0] if bad else 'length'}"
        print(f"ok  {k:14s} {len(got)} cases")
    print("all six solutions agree")


if __name__ == "__main__":
    main()
