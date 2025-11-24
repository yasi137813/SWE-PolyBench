## SWE-PolyBench: A multi-language benchmark for repository level evaluation of coding agents

<div align="center">
  
[![Website](https://img.shields.io/badge/Website-Visit-blue?style=for-the-badge)](https://amazon-science.github.io/SWE-PolyBench/)
[![Paper](https://img.shields.io/badge/Paper-arXiv-red?style=for-the-badge)](https://arxiv.org/abs/2504.08703)
[![Dataset](https://img.shields.io/badge/Dataset-HuggingFace-yellow?style=for-the-badge)](https://huggingface.co/datasets/AmazonScience/SWE-PolyBench)

</div>

SWE-PolyBench is a multi-language, repository-level software engineering benchmark containing 2110 curated issues in four languages (Java, JavaScript, TypeScript, and Python). It includes a stratified subset of 500 issues (SWE-PolyBench500) for rapid experimentation. Please find more details below.

## Datasets
The datasets are available on HuggingFace. The full dataset (PB) (`AmazonScience/SWE-PolyBench`) contains 2110 instances, and a sampled dataset (500 instances total) called `PB500` (`AmazonScience/SWE-PolyBench_500`) contains 125 instances from each language with a good distribution of task categories: Bug Fix, Feature, and Refactoring (40-40-20 split). We also ensured representation from all repositories.

## Evaluation
The main file to run is `src/poly_bench_evaluation/run_evaluation.py`. The following parameters are available:
- `--dataset-path` (required): The path to the datasets.
- `--predictions-path`: The model-generated `.jsonl` predictions file. The file at minimum needs to have `instance_id` and `model_patch` keys. The `model_patch` key should ONLY be a string (str).
- `--result-path` (required): The directory path to output the instance-level results.
- `--num-threads`: Default is 1. For a machine with 16-core CPU and 64GB RAM, 10-12 threads are recommended.
- `--evaluate-gold`: Whether to run the gold code patch evaluator. If this flag is used, the `predictions-path` parameter is not required and will be overwritten even if provided. To evaluate a model-generated patch, please do not use the `--evaluate-gold` flag.
- `--repo-path`: The directory to store base repos.
- `--delete-image`: Whether to delete the instance-level image. Note that deleting the image is recommended if you have limited storage. Use the `--delete-image` flag to set it to True.
- `--skip-existing`: Whether to skip existing evaluations in `result-path`. If set to true, the instances that are already available in result-path will be skipped.
- `--metrics-only`: This flag, when set, will only compute the file retrieval metrics and the pass rate will not be computed. Typically this flag may be used after the pass rates are computed.
- `--node-metrics`: Use this flag to also compute node retrieval metrics (this will increase the evaluation time).

## Docker Images
The dockerfiles have been tested on an `x86_64` Linux machine. Please create an issue if any of the dockerfiles fail to build. After being built, the docker image size varies, but it can take up to 5TB of storage for all instances if `--delete-image` is omitted. For `PB500` instances, the total docker image size is 1.2TB. No extra storage is necessary if `--delete-image` is set to True, as the docker images are deleted once the instance evaluation is done.

## Steps to Run
Using a conda environment with Python 3.11 is recommended.

1. Clone this repository.
2. Navigate to the cloned directory and from the root folder, install the requirements in a conda environment with Python >= 3.10 using `pip install -r requirements.txt`
3. Run `pip install -e .` from the root folder.
4. Run the evaluation using:
```sh
python3 src/poly_bench_evaluation/run_evaluation.py --dataset-path <dataset_path_or_hf_path> --result-path ./eval_logs
```

Sample command to evaluate gold code patches (from root directory of package):
```sh
python3 src/poly_bench_evaluation/run_evaluation.py --dataset-path AmazonScience/SWE-PolyBench --result-path ./eval_logs/ --num-threads 9 --repo-path ~/repos --delete-image --evaluate-gold
```

Sample command to evaluate model-generated patches (from root directory of package):
```sh
python3 src/poly_bench_evaluation/run_evaluation.py --dataset-path AmazonScience/SWE-PolyBench --result-path ./eval_logs/ --num-threads 9 --repo-path ~/repos --delete-image --predictions-path ./model_generated_predictions.jsonl --skip-existing
```
## Results

The instance-level results of each instance will be stored in `--result-path`. Instance-level results include the list of passing tests and failing tests. The combined result will be output to the root directory `./result.json` file. In the terminal, the pass rate alongside the total number of "resolved" instances will also be printed.

The test run logs of each instance will also be stored in `./run_logs_{language}` directory. The raw output from the test run can be found here.

## Runtime
If you are building all images and they are not available locally, please expect a long runtime. As we use instance-specific docker images, they take some time to build. If you have storage, please do not set `--delete-image`. This will reduce the runtime drastically the next time you run.

For running the sampled dataset, we expect the runtime to be ~7-8 hours (with 7-8 threads) when building images locally.

## Submission
To make a submission to the SWE-PolyBench leaderboard, please follow this [README](https://github.com/amazon-science/SWE-PolyBench/blob/submission/README.md).

## ✍️ Citation
If you find our work helpful, please use the following citation.
```
@misc{rashid2025swepolybenchmultilanguagebenchmarkrepository,
      title={SWE-PolyBench: A multi-language benchmark for repository level evaluation of coding agents}, 
      author={Muhammad Shihab Rashid and Christian Bock and Yuan Zhuang and Alexander Buchholz and Tim Esler and Simon Valentin and Luca Franceschi and Martin Wistuba and Prabhu Teja Sivaprasad and Woo Jung Kim and Anoop Deoras and Giovanni Zappella and Laurent Callot},
      year={2025},
      eprint={2504.08703},
      archivePrefix={arXiv},
      primaryClass={cs.SE},
      url={https://arxiv.org/abs/2504.08703}, 
}
```

## Troubleshooting
If you get a container conflict error (which may happen if you terminate your running code and run again), please execute this command in the terminal:
```sh
docker rm -f $(docker ps -a -q)
```
**Caution:** This will remove ALL running containers, so please proceed with caution.
