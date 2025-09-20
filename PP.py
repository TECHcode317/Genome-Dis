import numpy as np
import pandas as pd

import matplotlib.pyplot as plt
import seaborn as sns
from tqdm import tqdm
import optuna
# Settings
pd.set_option('display.max_columns', 500)
# Load Data
df = pd.read_csv('Dataset/train.csv')
test_df = pd.read_csv('Dataset/test.csv')
df.head()

df.info()
df.shape


df.isnull().sum() / len(df) * 100


df.describe()

df = df.drop(['Test 1', 'Test 2', 'Test 3', 'Test 4', 'Test 5','Patient First Name', 'Family Name', 'Father\'s name','Institute Name', 'Location of Institute', 'Parental consent'], axis=1)

df = df.rename(columns= {'Patient Age':'patient_age',
               'Genes in mother\'s side': 'mother_has_genetic_defect',
               'Inherited from father': 'father_has_genetic_defect',
               'Maternal gene': 'mothers_family_has_genetic_defect',
               'Paternal gene': 'fathers_family_has_genetic_defect',
               'Blood cell count (mcL)': 'blood_cell_count',
               'Mother\'s age': 'mothers_age',
               'Father\'s age': 'fathers_age',
               'Status': 'status',
               'Respiratory Rate (breaths/min)': 'respiratory_rate',
               'Heart Rate (rates/min': 'heart_rate',
               'Follow-up': 'follow_up_chance',
               'Gender': 'gender',
               'Birth asphyxia': 'birth_asphyxia',
               'Autopsy shows birth defect (if applicable)': 'autopsy_birth_defect_present',
               'Place of birth': 'place_of_birth',
               'Folic acid details (peri-conceptional)': 'folic_acid_details',
               'H/O serious maternal illness': 'pregnancy_complications',
               'H/O radiation exposure (x-ray)': 'radiation_exposure_history',
               'H/O substance abuse': 'substance_abuse',
               'Assisted conception IVF/ART': 'assisted_conception',
               'History of anomalies in previous pregnancies': 'previous_pregnancy_anomaly',
               'No. of previous abortion': 'num_prev_abortion',
               'Birth defects': 'birth_defects',
               'White Blood cell count (thousand per microliter)': 'white_blood_cell_count',
               'Blood test result': 'blood_test_result',
               'Symptom 1': 'symptom_1',
               'Symptom 2': 'symptom_2',
               'Symptom 3': 'symptom_3',
               'Symptom 4': 'symptom_4',
               'Symptom 5': 'symptom_5',
               'Genetic Disorder': 'genetic_disorder',
               'Disorder Subclass': 'disorder_subclass'})

df = df.drop('Patient Id', axis=1)
# test_df = test_df.drop('Patient Id', axis=1)
print(f'New dataframe shape: {df.shape}')

#New dataframe shape: (22083, 33)
df['autopsy_birth_defect_present'] = df['autopsy_birth_defect_present'].str.replace('None', 'No') 
df['radiation_exposure_history'] = df['radiation_exposure_history'].str.replace('-', 'Not applicable')
df['substance_abuse'] = df['substance_abuse'].str.replace('-', 'Not applicable')
df = df[df['genetic_disorder'].notna()]
df = df[df['disorder_subclass'].notna()]

plt.figure(figsize = (20,40))
plotnumber = 1

for i in tqdm(range(0,33), desc="Loading..."):
        ax = plt.subplot(11, 3, plotnumber)
        if plotnumber == 1:
            sns.histplot(x = df.columns[i], hue='genetic_disorder', data = df, ax = ax, discrete=True, legend=True, stat='percent')
        else:
            sns.histplot(x = df.columns[i], hue='genetic_disorder', data = df, ax = ax, discrete=True, legend=False, stat='percent')
        plt.title(f'Distribution of {df.columns[i]}')
        plt.xticks(rotation=45)
        plotnumber += 1
        

plt.tight_layout()
plt.show()


X = df.copy()
# X_test  = test_df.copy()

for colname in X.select_dtypes("object"):
    X[colname], _ = X[colname].factorize()
    
# for colname in X_test.select_dtypes("object"):
#     X_test[colname], _ = X_test[colname].factorize()
y1 = X.pop('genetic_disorder')
y2 = X.pop('disorder_subclass')
from sklearn.impute import SimpleImputer

my_imputer = SimpleImputer()
X = pd.DataFrame(my_imputer.fit_transform(X))

# X_test = pd.DataFrame(my_imputer.fit_transform(X_test))
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
scaler.fit(X)
X = scaler.transform(X)

# scaler.fit(X_test)
# X_test = scaler.transform(X_test)
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(X, y1)
