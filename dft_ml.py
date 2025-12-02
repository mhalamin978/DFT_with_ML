import pandas as pd
import numpy as np
import re
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

def parse_composition(formula):
    """
    Parses a chemical formula string (e.g., 'Ti0.25Al0.75') into a dictionary of element fractions.
    """
    elements = {}
    matches = re.findall(r'([A-Z][a-z]*)(\d*\.?\d*)', formula)
    for el, amt in matches:
        if amt == '':
            amt = 1.0
        else:
            amt = float(amt)
        elements[el] = amt
    return elements

def load_and_process_data(filepath):
    # Load data
    df = pd.read_csv(filepath)

    # Clean H_expt: remove non-numeric characters (like 'a', 'b', 'c')
    # We use regex to extract the float number at the start of the string
    df['H_expt_clean'] = df['H_expt'].astype(str).apply(lambda x: float(re.search(r'-?\d+\.?\d*', x).group()))

    # Calculate H_DFT
    # H_DFT - H_expt is given, so H_DFT = (H_DFT - H_expt) + H_expt
    # Note: The column name in the file is 'H_DFT - H_expt'
    df['H_DFT'] = df['H_DFT - H_expt'] + df['H_expt_clean']

    # Parse Composition
    compositions = df['Composition'].apply(parse_composition).apply(pd.Series).fillna(0)
    df = pd.concat([df, compositions], axis=1)
    
    # Get all unique elements found
    element_cols = compositions.columns.tolist()

    return df, element_cols

def main():
    filepath = r'f:\DFT_with_ml\dft_dataset_1.csv'
    df, element_cols = load_and_process_data(filepath)

    print("Data Loaded and Processed. Shape:", df.shape)
    print("Elements found:", element_cols)

    # Define Features and Target
    # Features: H_DFT, nv.e., Element Fractions, Space Group
    # We need to handle Space Group (categorical) and others (numerical)
    
    feature_cols = ['H_DFT', 'nv.e.'] + element_cols + ['Space Group']
    target_col = 'H_expt_clean'

    X = df[feature_cols]
    y = df[target_col]

    # Preprocessing pipeline
    # Numeric features: H_DFT, nv.e., elements -> StandardScaling (optional but good for NN)
    # Categorical features: Space Group -> OneHotEncoding

    numeric_features = ['H_DFT', 'nv.e.'] + element_cols
    categorical_features = ['Space Group']

    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), numeric_features),
            ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
        ])

    # Split Data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # --- Linear Regression ---
    lr_pipeline = Pipeline(steps=[('preprocessor', preprocessor),
                                  ('regressor', LinearRegression())])
    
    lr_pipeline.fit(X_train, y_train)
    y_pred_lr = lr_pipeline.predict(X_test)
    
    rmse_lr = np.sqrt(mean_squared_error(y_test, y_pred_lr))
    mae_lr = mean_absolute_error(y_test, y_pred_lr)

    # --- Neural Network ---
    # MLPRegressor
    nn_pipeline = Pipeline(steps=[('preprocessor', preprocessor),
                                  ('regressor', MLPRegressor(hidden_layer_sizes=(64, 32), max_iter=2000, random_state=42))])
    
    nn_pipeline.fit(X_train, y_train)
    y_pred_nn = nn_pipeline.predict(X_test)

    rmse_nn = np.sqrt(mean_squared_error(y_test, y_pred_nn))
    mae_nn = mean_absolute_error(y_test, y_pred_nn)

    # --- Baseline (DFT) ---
    # We compare H_DFT directly to H_expt on the test set
    # Note: X_test contains 'H_DFT' but it's scaled in the pipeline. We need the original values.
    # We can extract it from the original dataframe using the index of y_test
    dft_preds = df.loc[y_test.index, 'H_DFT']
    rmse_dft = np.sqrt(mean_squared_error(y_test, dft_preds))
    mae_dft = mean_absolute_error(y_test, dft_preds)

import pandas as pd
import numpy as np
import re
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

def parse_composition(formula):
    """
    Parses a chemical formula string (e.g., 'Ti0.25Al0.75') into a dictionary of element fractions.
    """
    elements = {}
    matches = re.findall(r'([A-Z][a-z]*)(\d*\.?\d*)', formula)
    for el, amt in matches:
        if amt == '':
            amt = 1.0
        else:
            amt = float(amt)
        elements[el] = amt
    return elements

def load_and_process_data(filepath):
    # Load data
    df = pd.read_csv(filepath)

    # Clean H_expt: remove non-numeric characters (like 'a', 'b', 'c')
    # We use regex to extract the float number at the start of the string
    df['H_expt_clean'] = df['H_expt'].astype(str).apply(lambda x: float(re.search(r'-?\d+\.?\d*', x).group()))

    # Calculate H_DFT
    # H_DFT - H_expt is given, so H_DFT = (H_DFT - H_expt) + H_expt
    # Note: The column name in the file is 'H_DFT - H_expt'
    df['H_DFT'] = df['H_DFT - H_expt'] + df['H_expt_clean']

    # Parse Composition
    compositions = df['Composition'].apply(parse_composition).apply(pd.Series).fillna(0)
    df = pd.concat([df, compositions], axis=1)
    
    # Get all unique elements found
    element_cols = compositions.columns.tolist()

    return df, element_cols

def main():
    filepath = r'f:\DFT_with_ml\dft_dataset_1.csv'
    df, element_cols = load_and_process_data(filepath)

    print("Data Loaded and Processed. Shape:", df.shape)
    print("Elements found:", element_cols)

    # Define Features and Target
    # Features: H_DFT, nv.e., Element Fractions, Space Group
    # We need to handle Space Group (categorical) and others (numerical)
    
    feature_cols = ['H_DFT', 'nv.e.'] + element_cols + ['Space Group']
    target_col = 'H_expt_clean'

    X = df[feature_cols]
    y = df[target_col]

    # Preprocessing pipeline
    # Numeric features: H_DFT, nv.e., elements -> StandardScaling (optional but good for NN)
    # Categorical features: Space Group -> OneHotEncoding

    numeric_features = ['H_DFT', 'nv.e.'] + element_cols
    categorical_features = ['Space Group']

    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), numeric_features),
            ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
        ])

    # Split Data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # --- Linear Regression ---
    lr_pipeline = Pipeline(steps=[('preprocessor', preprocessor),
                                  ('regressor', LinearRegression())])
    
    lr_pipeline.fit(X_train, y_train)
    y_pred_lr = lr_pipeline.predict(X_test)
    
    rmse_lr = np.sqrt(mean_squared_error(y_test, y_pred_lr))
    mae_lr = mean_absolute_error(y_test, y_pred_lr)

    # --- Neural Network ---
    # MLPRegressor
    nn_pipeline = Pipeline(steps=[('preprocessor', preprocessor),
                                  ('regressor', MLPRegressor(hidden_layer_sizes=(64, 32), max_iter=2000, random_state=42))])
    
    nn_pipeline.fit(X_train, y_train)
    y_pred_nn = nn_pipeline.predict(X_test)

    rmse_nn = np.sqrt(mean_squared_error(y_test, y_pred_nn))
    mae_nn = mean_absolute_error(y_test, y_pred_nn)

    # --- Baseline (DFT) ---
    # We compare H_DFT directly to H_expt on the test set
    # Note: X_test contains 'H_DFT' but it's scaled in the pipeline. We need the original values.
    # We can extract it from the original dataframe using the index of y_test
    dft_preds = df.loc[y_test.index, 'H_DFT']
    rmse_dft = np.sqrt(mean_squared_error(y_test, dft_preds))
    mae_dft = mean_absolute_error(y_test, dft_preds)

    print("\n--- Results ---")
    print(f"Baseline (DFT)      - RMSE: {rmse_dft:.4f}, MAE: {mae_dft:.4f}")
    print(f"Linear Regression   - RMSE: {rmse_lr:.4f}, MAE: {mae_lr:.4f}")
    print(f"Neural Network      - RMSE: {rmse_nn:.4f}, MAE: {mae_nn:.4f}")

    # Improvement check
    print("\n--- Improvement ---")
    print(f"LR Improvement over DFT (RMSE): {rmse_dft - rmse_lr:.4f}")
    print(f"NN Improvement over DFT (RMSE): {rmse_dft - rmse_nn:.4f}")

    # Save predictions to CSV for inspection
    results_df = pd.DataFrame({
        'H_expt': y_test,
        'H_DFT': dft_preds,
        'H_Pred_LR': y_pred_lr,
        'H_Pred_NN': y_pred_nn
    })
    results_df['Error_DFT'] = results_df['H_DFT'] - results_df['H_expt']
    results_df['Error_LR'] = results_df['H_Pred_LR'] - results_df['H_expt']
    results_df['Error_NN'] = results_df['H_Pred_NN'] - results_df['H_expt']
    
    results_df.to_csv('f:\\DFT_with_ml\\model_predictions.csv', index=False)
    print("\nPredictions saved to model_predictions.csv")

if __name__ == "__main__":
    main()
