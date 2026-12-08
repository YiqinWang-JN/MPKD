# MPKD: Mutual Prototype Knowledge Distillation for Cross-domain EEG Emotion Recognition

This repository accompanies the paper **MPKD: Mutual Prototype Knowledge Distillation for Cross-domain EEG Emotion Recognition**.

**MPKD** preserves cross-domain inter-class relationships through soft prototype-guided distributions and enables bidirectional knowledge transfer between prototype-derived knowledge and target-domain predictions. Direction-specific stop-gradient operations facilitate mutual distillation.

## Experimental Results

### Cross-subject emotion recognition on SEED and SEED-IV

Classification accuracy (ACC) and standard deviation (STD) are reported in percentages under the leave-one-subject-out (LOSO) evaluation protocol.

| Method | Year | SEED ACC (%) | SEED STD (%) | SEED-IV ACC (%) | SEED-IV STD (%) |
|:--|:--:|--:|--:|--:|--:|
| BiDANN | 2018 | 83.28 | 9.60 | — | — |
| DAN | 2018 | — | — | 58.87 | 8.13 |
| TCA | 2019 | 64.00 | 14.66 | 53.97 | 8.05 |
| MMD | 2019 | 80.88 | 10.10 | — | — |
| BiHDM | 2020 | — | — | 69.03 | 8.66 |
| SA | 2020 | 69.00 | 10.89 | 64.44 | 8.66 |
| MEERNet | 2021 | — | — | 71.00 | 12.10 |
| UDDA | 2022 | 88.10 | 6.54 | 73.14 | 9.43 |
| PCDG | 2023 | 87.30 | 2.10 | 73.60 | 5.10 |
| PR-PL | 2023 | 93.06\* | 5.12\* | 81.32\* | 8.53\* |
| GUSA | 2024 | 91.77\* | 5.91\* | 75.12 | 7.99 |
| GDDN | 2024 | 92.54 | 3.65 | 75.65 | 5.47 |
| DA-CapsNet | 2024 | 84.63 | 9.09 | — | — |
| PL-DCP | 2024 | — | — | 65.15 | 10.34 |
| MSCL | 2024 | 88.18 | 7.55 | — | — |
| DBPM | 2025 | 94.86 | 6.43 | 78.90 | 9.71 |
| DBPM | 2025 | 95.42\* | 6.05\* | 80.54\* | 8.97\* |
| ASJDA | 2025 | 93.75 | — | **80.29** | — |
| EmT | 2025 | 80.20 | 11.50 | — | — |
| STCBI-Nets | 2025 | 90.21 | 7.76 | 75.17 | 8.82 |
| LGDAAN | 2025 | 89.09 | 7.76 | 74.12 | 8.45 |
| UACL-Net | 2026 | <ins>94.88</ins> | 3.86 | — | — |
| EmotionCLIP | 2026 | 88.69 | 4.82 | 73.50 | 9.73 |
| MPKD (Ours) | — | **95.55** | 6.10 | <ins>79.72</ins> | 8.06 |
| MPKD (Ours) | — | 95.94\* | 5.97\* | 82.55\* | 9.20\* |

**Notes:**
- All baseline results are taken from prior publications, as reported in Table 1 of our manuscript.
- The highest and second-highest average accuracies are shown in **bold** and <ins>underlined</ins>, respectively.
- Values marked with an asterisk (\*) correspond to the best session-level results and are excluded from average accuracy rankings.
- A dash (—) indicates that the corresponding result is not reported.

MPKD achieves the highest reported average accuracy on SEED (95.55%) and the second-highest reported average accuracy on SEED-IV (79.72%) among the compared methods. Among methods reporting best session-level results, MPKD achieves the highest accuracies on both datasets (95.94% and 82.55%, respectively).
