#!/usr/bin/env bash
# Step 11 on the HPC: the answers of one model to the test set (scripts/11_evaluate_models.py generate), on GPUs.
# Submit from the root of the repository (the job runs there); the GPUs by the model's size (bfloat16 weights must fit,
# 24 GB per RTX 3090): 14B -> 2, 23B -> 4.
#
#   sbatch --gres=gpu:3090:2 scripts/hpc/11_generate.sbatch /gpfs/.../models/Luciole-14B-KD-Math-Instruct-1.1
#   sbatch --gres=gpu:3090:4 scripts/hpc/11_generate.sbatch /gpfs/.../models/Luciole-23B-Instruct-1.1 all
#
# Second argument: the part (test, paraphrases, all; default all). Answers go to data/processed/evaluation/<model>.jsonl
# as they arrive; a requeued job (the partitions preempt with REQUEUE) goes on where it stopped. Copy that file to the
# same path on the PC and run `python scripts/11_evaluate_models.py score` there (it needs stlgen and stlsat).
# Environment: the conda environment stl-eval (CONDA_ENV) of the module Miniforge3, with torch (CUDA 12.8 build),
# transformers 5.26.0, accelerate and requests.
#SBATCH --job-name=stl-eval
#SBATCH --partition=owner_dse
#SBATCH --account=dse
#SBATCH --qos=batch
#SBATCH --gres=gpu:3090:2
#SBATCH --cpus-per-task=4
#SBATCH --mem=64G
#SBATCH --time=08:00:00
#SBATCH --requeue
#SBATCH --open-mode=append
#SBATCH --output=slurm-%x-%j.out

set -eo pipefail   # no -u: conda's activation scripts read unset variables

if [[ $# -lt 1 || $# -gt 2 ]]; then
    printf 'Usage: sbatch [--gres=gpu:3090:N] %s MODEL_DIR [test|paraphrases|all]\n' "$0" >&2
    exit 2
fi
model=$1
part=${2:-all}
cd "${SLURM_SUBMIT_DIR:-.}"
if [[ ! -f scripts/11_evaluate_models.py ]]; then
    printf 'Submit from the root of STL-dataset-builder (now in %s).\n' "$PWD" >&2
    exit 2
fi
if [[ ! -f "$model/config.json" ]]; then
    printf 'Not a model folder (no config.json): %s\n' "$model" >&2
    exit 2
fi

module load Miniforge3/24.11.3-0
eval "$(conda shell.bash hook)"
conda activate "${CONDA_ENV:-stl-eval}"
export HF_HUB_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 TOKENIZERS_PARALLELISM=false

printf 'Job %s on %s, restart %s, %s\n' "${SLURM_JOB_ID:-}" "$(hostname)" "${SLURM_RESTART_COUNT:-0}" "$(date -Is)"
git rev-parse HEAD
nvidia-smi --query-gpu=index,name,memory.total,driver_version --format=csv
python -c 'import sys, torch, transformers; print(sys.version.split()[0], torch.__version__, torch.version.cuda, transformers.__version__); assert torch.cuda.is_available(), "no GPU visible to torch"; print(torch.cuda.device_count(), "GPU(s):", torch.cuda.get_device_name(0))'

python scripts/11_evaluate_models.py generate --model "$model" --part "$part"
