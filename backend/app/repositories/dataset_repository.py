import pandas as pd 
DATASET_PATH="datasets\StudentPerformanceFactors.csv"

def load_dataset():
    return pd.read_csv(DATASET_PATH)