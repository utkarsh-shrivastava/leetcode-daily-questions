# Test all six solutions of 3964 on the examples plus random cases; they must all agree.
# Run: python3 test_p3964.py   (the six are compiled and run side by side)
import random, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLES = [([0, 0, 0, 0], 2), ([0, 0, 0, 2, 0], 1), ([0, 0, 0, 0, 1, 0, 2, 0, 0, 0], 2)]


def reference(lights):
    """independent check: try every set of new bulbs (as bit masks) and keep the smallest one that lights the road"""
    n = len(lights)
    full = (1 << n) - 1
    reach = lambda i, v: sum(1 << j for j in range(n) if abs(i - j) <= v)
    have = 0
    for i, v in enumerate(lights):
        if v > 0:
            have |= reach(i, v)
    new = [reach(i, 1) for i in range(n)]
    best = n
    for pick in range(1 << n):
        if bin(pick).count("1") < best:
            got = have
            for i in range(n):
                if pick >> i & 1:
                    got |= new[i]
            if got == full:
                best = bin(pick).count("1")
    return best


def cases():
    random.seed(3964)
    out = [c for c, _ in EXAMPLES] + [[0], [1], [0, 0], [0, 1], [0, 0, 0], [9] + [0] * 8, [0] * 10]
    for _ in range(3000):
        n = random.randint(1, 10)
        top = random.choice([1, 2, n])
        chance = random.choice([0.1, 0.25, 0.5])
        out.append([random.randint(1, min(top, n)) if random.random() < chance else 0 for _ in range(n)])
    return out


def encode(cs):
    return "\n".join([str(len(cs))] + [f"{len(c)} " + " ".join(map(str, c)) for c in cs]) + "\n"


def main():
    cs = cases(); inp = encode(cs)
    ref = [reference(c) for c in cs]
    for (c, want), got in zip(EXAMPLES, ref):
        assert got == want, (c, want, got)
    print(f"reference: {len(ref)} cases")
    build = Path(tempfile.mkdtemp())

    def solve(name):
        if name.endswith(".py"):
            cmd = [sys.executable, str(HERE / name)]
        elif name.endswith(".java"):
            d = build / name[:-5]; d.mkdir()
            subprocess.run(["javac", "-d", str(d), str(HERE / name)], check=True)
            cmd = ["java", "-cp", str(d), name[:-5]]
        else:
            exe = build / f"{name[:-4]}_cpp"
            subprocess.run(["g++", "-std=c++17", "-O2", "-o", str(exe), str(HERE / name)], check=True)
            cmd = [str(exe)]
        return [int(x) for x in subprocess.run(cmd, input=inp, capture_output=True, text=True, check=True).stdout.split()]

    names = ["brute.py", "optimal.py", "Brute.java", "Optimal.java", "brute.cpp", "optimal.cpp"]
    with ThreadPoolExecutor(3) as pool:
        for name, got in zip(names, pool.map(solve, names)):
            bad = [i for i, (x, y) in enumerate(zip(ref, got)) if x != y]
            assert not bad and len(got) == len(ref), f"{name} disagrees on {cs[bad[0]] if bad else 'length'}"
            print(f"ok  {name:14s} {len(got)} cases")
    print("all six solutions agree")


if __name__ == "__main__":
    main()
