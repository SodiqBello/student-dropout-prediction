# Which students are at risk of dropping out, and how early can we tell?

**Aim:** To find which methods give reliable, interpretable predictions of student dropout, and how those predictions could support early-warning systems in universities.

## Introduction

Students leave university for many reasons, including money problems, academic difficulty and the quality of support they receive [1]. Knowing early who is at risk gives a university time to offer help. Accurate prediction is not enough on its own, though. In a Dutch field experiment, an early-warning system identified students at risk, but the counselling based on it did not reduce dropout [2].

About a third of the students in this dataset left their course. I used machine learning to test how well that can be predicted at enrolment, after one semester and after two.

This was one of my assigned tasks for my MSc Data Science. I later checked it, [corrected it](docs/what_i_fixed.md) and added the question of timing.

## What I found

- **One semester makes the difference.** Suppose advisers can contact the 20% of students at highest risk. Using enrolment details alone, 65% of those contacted would have dropped out. After first-semester results, it is 87%. Waiting for the second semester only raises it to 92%.
- **Enrolment details are a weak and uneven guide.** At that point the model reaches 56% of the men who drop out, but only 26% of the women.
- **It can't find everyone.** Even after semester 1, contacting one student in five reaches 54% of those who leave.

![Share of contacted students who dropped out: 65% at enrolment, 87% after semester 1, 92% after semester 2, against 32% picked at random](figures/how_early.png)

| When | Contacted students who drop out | Dropouts reached | AUC (95% range) |
|---|---|---|---|
| At enrolment | 65% | 40% | 0.77 (0.75 to 0.78) |
| After semester 1 | 87% | 54% | 0.88 (0.87 to 0.89) |
| After semester 2 | 92% | 57% | 0.91 (0.90 to 0.92) |

*AUC is the chance that a student who drops out is ranked above one who doesn't. 0.5 is a coin toss.*

## What a university could take from this

- **Use first-semester results as the trigger for support.** By then the predictions are accurate enough to be useful, and there is still time to offer help.
- **Don't single out individuals at enrolment.** Offer support to everyone at that stage, because the model is often wrong and its mistakes fall unevenly.
- **Check for bias before using it.** The gap between men and women narrows after semester 1 (62% and 47% reached) but does not close.

![Share of students who dropped out that the model would have reached, for women and men at each stage](figures/gender_check.png)

## The mistake that taught me the most

Course codes are numbers, but they are names, not amounts: Tourism is 9254 and Animation is 171. My report said I had handled this. My code had not, and nothing failed to warn me.

Fixing it improved logistic regression by about one percentage point. It did not help the random forest, which can work around the problem. [What I fixed, and why](docs/what_i_fixed.md) explains this and the other corrections.

## The notebooks

| Notebook | What it does |
|---|---|
| [01_explore](notebooks/01_explore.ipynb) | Who drops out, by course, background and results |
| [02_original_and_corrected](notebooks/02_original_and_corrected.ipynb) | Logistic regression and random forest, before and after the fix |
| [03_how_early](notebooks/03_how_early.ipynb) | Prediction at three moments, and the check on men and women |

The column groups and models they share are in [features.py](notebooks/features.py). Notebook 3 uses logistic regression, because it gained from the fix and is easier to explain.

## Limitations

- **One institution in Portugal,** with students who enrolled between 2008 and 2019. The results may not carry over to other universities.
- **"Dropout" is broad.** It includes students who moved to another course or institution, which may be a good outcome for them.
- **It finds patterns, not causes.** It can suggest whom to talk to, not what would help them stay.
- **Fee and debt records are left out of the main results,** because the source doesn't say when they were recorded. Including them raises the enrolment figure from 65% to 78%.
- **Some students had probably already left.** 349 had no first-semester assessments. Without them, the AUC after semester 1 is still 0.87.

**Next steps:** test on later intakes, and find out why women who drop out are harder to identify.

## Run it yourself

The data is included. You need Python 3.10 to 3.13.

```bash
pip install -r requirements.txt
```

Then run the notebooks from the `notebooks` folder.

## References

1. Apumayta, R. Q., Cayllahua, J. C., Pari, A. C., Choque, V. I., Valverde, J. C. C. and Ataypoma, D. H. (2024). University dropout: A systematic review of the main determinant factors (2020-2024). *F1000Research*, 13, 942. https://doi.org/10.12688/f1000research.154263.2
2. Plak, S., Cornelisz, I., Meeter, M. and van Klaveren, C. (2022). Early warning systems for more effective student counselling in higher education: Evidence from a Dutch field experiment. *Higher Education Quarterly*, 76(1), 131-152. https://doi.org/10.1111/hequ.12298

## Data source

Realinho, V., Vieira Martins, M., Machado, J. and Baptista, L. (2021). *Predict Students' Dropout and Academic Success* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5MC89. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [data/README.md](data/README.md).
