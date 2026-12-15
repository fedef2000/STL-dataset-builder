"""
Step 10: the test set, descriptions of set 1 kept out of training (src/dataset/testset.py).

    python scripts/10_build_test_set.py              # data/dataset/test/: test.jsonl, paraphrases.jsonl, report.md
    python scripts/10_build_test_set.py --resample   # draw the test again (replaces selection.json)

The first run draws the test and freezes it in data/dataset/test/selection.json; later runs read it, so the test stays
the same after a new round trip or new paraphrases (run this step after them: the files follow set 1). The other
formulas accepted for an ambiguous description are read from data/dataset/test/alternatives.jsonl. Needs stlgen
with the parse command (config.STLGEN_BIN), as step 8. No model is called.
"""
import argparse
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from src.dataset import testset

sys.stdout.reconfigure(encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--resample", action="store_true", help="draw the test again, replacing selection.json")
    args = parser.parse_args()
    info = testset.build(resample=args.resample)
    test, para = info["test"], info["para"]
    print(("Drawn" if info["drawn_now"] else "Read from selection.json") + f": {len(test)} descriptions of set 1 "
          f"({len({r['formula_id'] for r in test})} formulas, {len(info['test_keys'])} classes), "
          f"{len(para)} paraphrases")
    for c in sorted(testset.QUOTA):
        n = sum(r["complexity"] == c for r in test)
        print(f"  complexity {c if c < 4 else '4+'}: {n} (quota {testset.QUOTA[c]})")
    if info["missing"]:
        print(f"Warning: {len(info['missing'])} formula ids of selection.json are no longer in set 1")
    print(f"Alternatives (alternatives.jsonl): {sum(bool(r['alternatives']) for r in test)} descriptions, "
          f"{sum(bool(r['alternatives']) for r in para)} paraphrases")
    for warning in info["alternative_warnings"]:
        print(f"Warning: {warning}")
    print(f"Written to {testset.TEST_DIR.relative_to(BASE_DIR)}/")


if __name__ == "__main__":
    main()
