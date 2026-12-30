# Test all six solutions of 2053 on the examples plus random cases; they must all agree.
# Run: python3 solutions/p2053/test_p2053.py
import random, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
FRUIT = ["lemon", "kiwi", "mango", "kiwi", "apple", "mango", "grape"]  # the Short's example
EXAMPLES = [((["d", "b", "c", "b", "c", "a"], 2), "a"), ((["aaa", "aa", "a"], 1), "aaa"), ((["a", "b", "a"], 3), ""),
            ((FRUIT, 2), "apple"), ((FRUIT, 3), "grape"), ((FRUIT, 4), "")]


def reference(case):
    """independent check: list the distinct strings (first position == last position), then index it"""
    arr, k = case
    rev = arr[::-1]
    once = [s for i, s in enumerate(arr) if arr.index(s) == i and rev.index(s) == len(arr) - 1 - i]
    return once[k - 1] if k <= len(once) else ""


def cases():
    random.seed(2053)
    out = [c for c, _ in EXAMPLES] + [(["z"], 1), (["z", "z"], 1), (["z", "z"], 2)]
    for letters, top_len, top_n in [("ab", 2, 10), ("abc", 3, 25), ("abcdefghijklmnopqrstuvwxyz", 5, 40)]:
        for _ in range(1500):
            n = random.randint(1, top_n)
            arr = ["".join(random.choices(letters, k=random.randint(1, top_len))) for _ in range(n)]
            out.append((arr, random.randint(1, n)))
    return out


def encode(cs):
    return "\n".join([str(len(cs))] + [" ".join([str(k)] + arr) for arr, k in cs]) + "\n"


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
    ref = [reference(c) for c in cs]
    for k, cmd in runs.items():
        got = run(cmd, encode(cs))
        bad = [i for i, (x, y) in enumerate(zip(ref, got)) if x != y]
        assert not bad and len(got) == len(ref), f"{k} disagrees on {cs[bad[0]] if bad else 'length'}"
        print(f"ok  {k:14s} {len(got)} cases")
    print("all six solutions agree")


if __name__ == "__main__":
    main()
