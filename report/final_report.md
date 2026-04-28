# Final Report — Prompt Engineering on SST-2


This report summarizes the experiment comparing four prompt strategies across two FLAN-T5 models
on a 200-example subset of SST-2. The experiment saves raw responses, parsed predictions, and
aggregated metrics. An accuracy plot is included below.

## Metrics

| Model | Prompt | n | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| google/flan-t5-base | few_shot_3_examples | 200 | 0.935 | 0.944 | 0.936 | 0.940 |
| google/flan-t5-base | constraint_json | 198 | 0.914 | 0.926 | 0.917 | 0.922 |
| google/flan-t5-base | zero_shot_direct | 200 | 0.905 | 0.933 | 0.890 | 0.911 |
| google/flan-t5-base | cot_then_label | 200 | 0.890 | 0.948 | 0.844 | 0.893 |
| google/flan-t5-small | few_shot_3_examples | 200 | 0.870 | 0.855 | 0.917 | 0.885 |
| google/flan-t5-small | constraint_json | 200 | 0.850 | 0.806 | 0.954 | 0.874 |
| google/flan-t5-small | zero_shot_direct | 200 | 0.845 | 0.855 | 0.862 | 0.858 |
| google/flan-t5-small | cot_then_label | 200 | 0.830 | 0.871 | 0.807 | 0.838 |

![accuracy plot](/home/k-pkp/MU/ICT/NLP/results/accuracy_plot_latest.png)

## Key Findings

- Few-shot prompting performed best overall.
- The base model outperforms the small model across prompts.
- CoT became usable after prompt revision but was not the top strategy.
