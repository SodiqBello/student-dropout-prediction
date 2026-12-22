"""Column groups and models shared by the notebooks."""
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

SEED = 42

# Numbers that are only labels: code 9254 (Tourism) is not "more" than 171 (Animation).
CODED = [
    'Marital status', 'Application mode', 'Course', 'Previous qualification',
    'Nacionality', "Mother's qualification", "Father's qualification",
    "Mother's occupation", "Father's occupation",
]

# The source does not say when these were recorded, and they can change during the course.
FEES = ['Debtor', 'Tuition fees up to date']


def load_data(path='../data/data.csv'):
    """Read the UCI file. One column name ends in a stray tab, so names are stripped."""
    data = pd.read_csv(path, sep=';', encoding='utf-8-sig')
    data.columns = data.columns.str.strip()
    return data


def semester_columns(data, semester):
    return [c for c in data.columns if f'units {semester} sem' in c]


def make_model(model, columns, encode_codes=True):
    """Scale the numbers and, if asked, give each code its own yes/no column."""
    coded = [c for c in columns if c in CODED] if encode_codes else []
    numbers = [c for c in columns if c not in coded]
    prepare = ColumnTransformer([
        ('numbers', StandardScaler(), numbers),
        ('codes', OneHotEncoder(handle_unknown='ignore'), coded),
    ])
    return Pipeline([('prepare', prepare), ('model', model)])


def logistic_regression():
    return LogisticRegression(class_weight='balanced', max_iter=1000, random_state=SEED)


def random_forest():
    return RandomForestClassifier(
        n_estimators=200, class_weight='balanced', random_state=SEED, n_jobs=-1)
