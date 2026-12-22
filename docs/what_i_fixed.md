# What I fixed, and why

After my MSc I re-ran this project and checked the code against what my report said. These are the changes.

## 1. Course codes were treated as quantities

Nine columns, such as Course and Application mode, hold codes. Tourism is 9254 and Animation is 171, but Tourism is not "more" than Animation.

My report said these columns were one-hot encoded, which gives each code its own yes/no column. The notebook did not do that. It looked for categories by data type:

```python
categorical_features = X.select_dtypes(exclude=[np.number]).columns   # original
```

Every code is stored as a number, so this list was empty and all 36 columns were scaled as quantities. Nothing failed, and the output even printed `Categorical features: []`. The corrected version names the nine columns.

| Test on 1,328 students | Accuracy | Macro F1 |
|---|---|---|
| Logistic regression, original | 73.3% | 0.694 |
| Logistic regression, corrected | 74.6% | 0.710 |
| Random forest, original | 77.7% | 0.698 |
| Random forest, corrected | 77.0% | 0.670 |

**Why did only one model improve?** Logistic regression gives each column one weight per outcome, so a code read as a quantity can only push the prediction in one direction. A random forest cuts a column into ranges again and again, so it can work around the false order.

**How sure am I?** One split can mislead, so I repeated the comparison on 15. Logistic regression improved on 11, by about one point on average. The forest's accuracy did not change, and its macro F1 fell slightly (0.689 to 0.684).

**How to catch it next time:** print the list of categories and check it against the data dictionary, not the data types.

## 2. My conclusion about the best model was too strong

I recommended the random forest and said it handled the smaller groups better. It is more accurate overall, but it found only 36% of the students who were still enrolled. Logistic regression found 63%. Which is better depends on what the model is for.

## 3. The model could only be used after a year

The original used results from both semesters, while the report discussed early warning. [Notebook 3](../notebooks/03_how_early.ipynb) tests what can be predicted at enrolment, after semester 1 and after semester 2.

## 4. The results depend on the software version

With scikit-learn 1.6.1, my original numbers reproduce exactly. With 1.10, the same random forest code finds 56% of enrolled students instead of 36%. [Version 1.9 changed](https://scikit-learn.org/dev/whats_new/v1.9.html) how forests use weights when they sample students, and this model relies on those weights. I fixed the version in `requirements.txt` so that anyone can get the same results.
