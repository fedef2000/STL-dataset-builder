"""
Step 11: models on the test set of step 10 (src/evaluation/evaluate.py). A model reads each description with the
round trip's prompt and writes the formula; the comparator and stlsat say whether it is the dataset's.

    python scripts/11_evaluate_models.py generate --model PATH/Luciole-1B-Instruct-1.1             # the test
    python scripts/11_evaluate_models.py generate --model PATH/Luciole-1B-Instruct-1.1 --part all  # also paraphrases
    python scripts/11_evaluate_models.py generate --api anthropic/claude-sonnet-5.5:off --part all  # through OpenRouter
    python scripts/11_evaluate_models.py score                      # data/evaluation/: every model with answers
    python scripts/11_evaluate_models.py export                     # data/evaluation/answers.xlsx alone

generate runs the model locally with transformers, in its own environment: .venv-eval/bin/python (torch,
transformers, and requirements.txt). With GPUs (the HPC: scripts/hpc/11_generate.sbatch) the model is spread over all
of them, in bfloat16; without, it runs on CPU in float32. Answers go to data/processed/evaluation/<model>.jsonl
as they arrive: run it again to go on after a stop. With --api instead of --model, the model is called through
OpenRouter ('provider/model:reasoning', as in steps 5, 8, 9; needs OPENROUTER_API_KEY, runs in .venv): its answers go
to data/processed/evaluation/<model>.jsonl (claude-sonnet-5.5; a reasoning other than off is added to the name).
score needs stlgen with the parse command and stlsat (as step 8).
"""
import argparse
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from src.evaluation import evaluate

sys.stdout.reconfigure(encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    gen = sub.add_parser("generate", help="answers of a local model to the test's descriptions")
    which = gen.add_mutually_exclusive_group(required=True)
    which.add_argument("--model", help="folder of the model (Hugging Face files)")
    which.add_argument("--api", metavar="SPEC", help="a model through OpenRouter, e.g. anthropic/claude-sonnet-5.5:off")
    gen.add_argument("--part", choices=["test", "paraphrases", "all"], default="test",
                     help="test (default), paraphrases, or all (test first)")
    gen.add_argument("--limit", type=int, help="answer at most N descriptions (a trial)")
    gen.add_argument("--dtype", help="float32 or bfloat16 (default: bfloat16 on GPU, float32 on CPU)")
    gen.add_argument("--max-new-tokens", type=int, default=evaluate.MAX_NEW_TOKENS)
    gen.add_argument("--workers", type=int, default=8, help="--api: calls at the same time (default 8)")
    gen.add_argument("--budget", type=float, default=5.0, help="--api: no new call past this many dollars (default 5)")
    sc = sub.add_parser("score", help="results and reports of the models with stored answers")
    sc.add_argument("--model", action="append", help="only this model (folder name); repeatable")
    sc.add_argument("--no-sat", action="store_true", help="without stlsat (the comparator only)")
    sub.add_parser("export", help="data/evaluation/answers.xlsx from the results already scored")
    args = parser.parse_args()
    if args.command == "generate":
        parts = ["test", "paraphrases"] if args.part == "all" else [args.part]
        if args.api:
            evaluate.generate_api(args.api, parts, args.limit, args.workers, args.budget)
        else:
            evaluate.generate(args.model, parts, args.limit, args.dtype, args.max_new_tokens)
    elif args.command == "export":
        for sheet, n in evaluate.export().items():
            print(f"{sheet}: {n} rows")
        print(f"Written to {evaluate.XLSX.relative_to(BASE_DIR)}")
    else:
        scored = evaluate.write(args.model, use_sat=not args.no_sat)
        for model, rows in scored.items():
            for part in evaluate.PARTS:
                rs = [r for r in rows if r["part"] == part]
                if rs:
                    _, macro = evaluate.accuracy_by_complexity(rs)
                    print(f"{model}, {part}: {sum(r['correct'] for r in rs)}/{len(rs)} correct, mean over "
                          f"complexities {macro:.1%}")
        print(f"Written to {evaluate.RESULTS_DIR.relative_to(BASE_DIR)}/")


if __name__ == "__main__":
    main()
