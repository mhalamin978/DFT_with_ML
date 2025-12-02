# DFT_with_ML
# ML-DFT: Machine-Learned Surrogate for DFT

This project implements a machine learning model that approximates Density Functional Theory (DFT) calculations.  
Given atomic structures as input, the model predicts DFT-level properties such as total energy (and optionally forces), enabling much faster simulations once trained.

---

## Features

- Predict DFT total energies from atomic configurations  
- Optional force prediction for use in molecular dynamics  
- Support for common structure formats (`.xyz`, `.vasp`, etc.)  
- Train/valid/test split with configurable data loaders  
- Evaluation scripts for MAE/RMSE and basic error analysis  

---
