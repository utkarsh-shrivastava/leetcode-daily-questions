# Test all six solutions of 2060 on the examples plus random cases; they must all agree.
# Run: python3 test_p2060.py
import itertools, random, re, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLES = [("internationalization", "i18n", True), ("l123e", "44", True), ("a5b", "c5b", False),
            ("112s", "g841", True), ("ab", "a2", False)]
MAX = 5  # the independent check lists every original word up to this length


def encodings(word):
    """every encoded string of a word: split it, then keep or replace each piece"""
    if not word:
        return {""}
    out = set()
    for k in range(1, len(word) + 1):
        for rest in encodings(word[k:]):
            out.add(word[:k] + rest)
            out.add(str(k) + rest)
    return out


def longest(s):
    return sum(int(x) if x.isdigit() else 1 for x in re.findall(r"\d+|[a-z]", s))


def three_digit_runs_only(s):
    return all(len(x) <= 3 for x in re.findall(r"\d+", s))


def random_string(rng, digits):
    while True:
        s = "".join(rng.choice(digits if rng.random() < 0.55 else "ab") for _ in range(rng.randint(1, 8)))
        if three_digit_runs_only(s):
            return s


def cases():
    """returns (pairs, expected); expected is None where only the brute force can judge"""
    rng = random.Random(2060)
    pairs = [(a, b) for a, b, _ in EXAMPLES]
    want = [w for *_, w in EXAMPLES]
    # part 1: independent check. Encode every word over {a, b} up to length 5 and see which strings share a word.
    words_of = {}
    for n in range(1, MAX + 1):
        for w in map("".join, itertools.product("ab", repeat=n)):
            for e in encodings(w):
                words_of.setdefault(e, set()).add(w)
    pool = [e for e in sorted(words_of) if three_digit_runs_only(e)]
    while len(pairs) < 3000:
        a, b = rng.choice(pool), rng.choice(pool)
        if min(longest(a), longest(b)) <= MAX:  # so any shared word is in the list
            pairs.append((a, b)); want.append(bool(words_of[a] & words_of[b]))
    # part 2: random strings, including bigger numbers
    for _ in range(3000):
        digits = rng.choice(["12", "123", "123456789"])
        pairs.append((random_string(rng, digits), random_string(rng, digits))); want.append(None)
    pairs += [("999", "999"), ("999", "a998"), ("999a", "a999"), ("1", "a"), ("a", "b")]
    want += [True, True, True, True, False]
    return pairs, want


def main():
    pairs, want = cases()
    inp = f"{len(pairs)}\n" + "".join(f"{a} {b}\n" for a, b in pairs)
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
    ref = [r if w is None else w for w, r in zip(want, results["brute.py"])]
    print(f"{len(ref)} cases ({sum(w is not None for w in want)} with an independent answer), {sum(ref)} true")
    for k, v in results.items():
        bad = [i for i, (x, y) in enumerate(zip(ref, v)) if x != y]
        assert not bad and len(v) == len(ref), f"{k} disagrees on case {bad[:1]}: {pairs[bad[0]] if bad else 'length'}"
        print(f"ok  {k:14s} {len(v)} cases")
    print("all six solutions agree")


if __name__ == "__main__":
    main()
