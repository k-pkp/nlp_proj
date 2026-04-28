# Applied NLP Mini Project Report (Option B)

## 1. Problem

### Task
This project solves binary sentiment classification on a small subset of SST-2 (GLUE). Given an input sentence, the system predicts one of two labels: `positive` or `negative`.

### Why This Problem
Sentiment classification is a widely used NLP task in product analytics, social listening, and customer support triage. Prompt engineering is relevant because many teams now use LLM APIs directly, where quality depends heavily on instruction design rather than model fine-tuning. This task is suitable for a mini-project because it has a standard benchmark dataset and clear quantitative metrics, making it straightforward to compare prompting strategies under the same conditions. The setup also keeps compute and implementation complexity low while still enabling meaningful analysis.

## 2. Method

### Dataset
- Dataset: GLUE SST-2
- Split used: validation
- Sample size: `200`
- Sampling seed: `42`

Optional details:
- Text field: `sentence` renamed to `text`
- Label mapping: `1 -> positive`, `0 -> negative`
- Sampling method: random sample from validation split

### Models
Default configuration in this project:
- Model 1: `google/flan-t5-small`
- Model 2: `google/flan-t5-base`
- Model 3 (optional): any additional local instruction model

### Prompt Engineering Strategies
1. `zero_shot_direct`
	- A short direct instruction with strict one-word output (`positive` or `negative`).
2. `few_shot_3_examples`
	- Adds three labeled examples before the test sentence to prime the classification pattern.
3. `cot_then_label`
	- Requests brief reasoning and enforces a final `LABEL: ...` line.
4. `constraint_json`
	- Forces JSON output with `label` and `confidence` fields.

For each strategy, mention your hypothesis before running:
- `zero_shot_direct`: expected to be stable and fast, with fewer format errors.
- `few_shot_3_examples`: expected to improve edge-case handling by in-context demonstration.
- `cot_then_label`: expected to help difficult cases but may add verbosity and parsing risk.
- `constraint_json`: expected to improve output consistency and downstream parsing reliability.

### Final Experimental Setup
- Number of evaluated examples: `200`
- Output files: `results/raw_predictions_*.jsonl`, `results/predictions_*.csv`, `results/metrics_*.csv`
- Plot file: `results/accuracy_plot_latest.png`

## 3. Results

### Main Metrics Table
Results from 200 SST-2 validation samples evaluated with 2 models across 4 prompt strategies.

| Model | Prompt | N | Accuracy | Precision | Recall | F1 |
|---|---|---:|---:|---:|---:|---:|
| google/flan-t5-base | few_shot_3_examples | 200 | 0.935 | 0.944 | 0.936 | 0.940 |
| google/flan-t5-base | constraint_json | 198 | 0.914 | 0.926 | 0.917 | 0.922 |
| google/flan-t5-base | zero_shot_direct | 200 | 0.905 | 0.933 | 0.890 | 0.911 |
| google/flan-t5-base | cot_then_label | 200 | 0.890 | 0.948 | 0.844 | 0.893 |
| google/flan-t5-small | few_shot_3_examples | 200 | 0.870 | 0.855 | 0.917 | 0.885 |
| google/flan-t5-small | constraint_json | 200 | 0.850 | 0.806 | 0.954 | 0.874 |
| google/flan-t5-small | zero_shot_direct | 200 | 0.845 | 0.855 | 0.862 | 0.858 |
| google/flan-t5-small | cot_then_label | 200 | 0.830 | 0.871 | 0.807 | 0.838 |

**Note:** All four prompt strategies now produce valid predictions. The best overall prompt is few-shot prompting, and the base model outperforms the small model across all strategies.

### Figure
Insert the latest chart from `results/accuracy_plot_latest.png`.

### Key Numerical Findings
- Best model + prompt combo: **google/flan-t5-base + few_shot_3_examples** - Accuracy=0.935, F1=0.940
- Worst combo: **google/flan-t5-small + cot_then_label** - Accuracy=0.830, F1=0.838
- Gap between best and worst: **0.105 accuracy points**
- Stability patterns: **Few-shot works best for both models; the larger model is consistently stronger; CoT is valid but not the top strategy**

## 4. Analysis

### What Worked
Few-shot prompting performed best overall. The three in-context examples helped the model map review style to sentiment labels and gave the strongest accuracy/F1 for both model sizes. The larger model (`google/flan-t5-base`) consistently outperformed `google/flan-t5-small`, which suggests that capacity still matters once the prompt is well formed. The fixed CoT prompt also worked reliably and produced valid outputs for both models, but it was slightly weaker than few-shot prompting.

### What Failed
The main failure mode from the earlier run was CoT prompt brittleness on the small model, where the model emitted the literal token `LABEL`. That was fixed by simplifying the prompt to request a plain final label. Constraint JSON was slightly less stable than the other strategies and produced two `unknown` predictions for the base model.

### Why
**Prompt design matters more than prompt length:** Few-shot prompting helped more than longer or more structured prompts in this run. That suggests the model benefits from concrete examples more than from extra verbal constraints.

**Model capacity still matters:** The base model was consistently stronger than the small model, especially on the strongest prompt strategy.

**Output format still matters:** The earlier CoT issue showed that a prompt can fail if the model is nudged toward the wrong literal format. After the prompt was simplified, the model started producing valid labels consistently.

## 5. Limitations and Future Work

- **Moderate sample:** 200 SST-2 examples is much better than the earlier smoke test, but still only one sampled validation slice.
- **Single model family:** FLAN-T5 is instruction-tuned but may not reflect behavior of causal LMs (Llama, Mistral) or closed-source APIs.
- **No temperature tuning:** All inference used `do_sample=False` (greedy decoding). Prompt echoing might improve with generation hyperparameter tuning.
- **Some output instability remains:** `constraint_json` produced a small number of `unknown` predictions, so structured outputs are not perfectly reliable.
- **Coarse evaluation:** No fine-grained error analysis by linguistic phenomenon (negation, sarcasm, domain-specific vocabulary).

Potential extensions:
- Test prompt strategies on causal LMs (Llama-2, Mistral-7B, GPT-3.5) to isolate seq2seq effects.
- Implement adaptive prompting: retry failed predictions with CoT or refined instructions.
- Add in-depth error analysis: categorize misclassifications (false positives vs. negatives, by text difficulty).
- Experiment with fine-grained prompt variants (more examples, multi-step reasoning, external knowledge).

This project evaluated four prompt-engineering strategies (zero-shot, few-shot, chain-of-thought, JSON-constrained) for sentiment classification using local FLAN-T5 models on 200 SST-2 validation examples. The strongest result came from few-shot prompting, with `google/flan-t5-base` achieving 0.935 accuracy and `google/flan-t5-small` achieving 0.870 accuracy. The final lesson is that prompt engineering does matter, but the best prompt is not necessarily the most verbose one. In this setup, concrete examples were more effective than pure instruction or constrained output formats, and the larger model handled the task more consistently.
