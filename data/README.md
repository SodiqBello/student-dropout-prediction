# Data

`data.csv` describes 4,424 undergraduates, one row each, who enrolled at a Portuguese polytechnic between 2008/09 and 2018/19. It is an unchanged copy of [Predict Students' Dropout and Academic Success](https://archive.ics.uci.edu/dataset/697) from the UCI Machine Learning Repository. The records are anonymised.

| Columns | What they cover |
|---|---|
| Background | Age, gender, nationality, marital status, parents' education and jobs |
| Admission | Course, application route, previous qualification and grades |
| Support and money | Scholarship, debt, fees up to date |
| Semesters 1 and 2 | Units enrolled, assessed and passed, and average grade |
| Economy | Unemployment, inflation and GDP |
| `Target` | Dropout, Enrolled or Graduate at the end of the course's normal length |

Things to know before using it:

- The file is separated by semicolons, not commas.
- Nine columns, including `Course`, hold codes that look like numbers. The source page lists what each code means.
- "Dropout" includes students who changed course or institution.
- 180 students have no units enrolled in either semester, yet 75 of them graduated. The source does not explain this.

## Licence and citation

The data is shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), which allows reuse with credit:

Realinho, V., Vieira Martins, M., Machado, J. and Baptista, L. (2021). *Predict Students' Dropout and Academic Success* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5MC89
