# SWYNEX-Intelligent-Feature
**Project:** Automated Daily Vegetable Price & Stock Demand Classifier (Task 3)

## What Was Added
1. **Intelligent Perishable & Margin Advisor:** Combines Random Forest classification with domain-specific threshold alerts (detecting leafy vegetable spoilage risk and wholesale price spikes).
2. **Error Handling:** Validates vegetable categories, prevents negative stock or unrealistic prices (`<= 0` or `> 1000`), and catches malformed weekday/weekend flags gracefully.
3. **Interactive UI:** Built a Streamlit interface for real-time shop-floor testing.

## Model Evaluation Examples
| Test Case | Input (`Item, Price, Stock, Weekend`) | Expected Output | Model Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **Eval 1 (High Demand)** | `Tomato, ₹85, 10kg, 1` | `High - Restock Urgently` + Wholesale Alert | `High - Restock Urgently` (92.0%) | Pass |
| **Eval 2 (Spoilage Risk)** | `Spinach, ₹15, 40kg, 0` | `Low - Discount` + Perishable Alert | `Low - Discount` (88.0%) | Pass |
| **Eval 3 (Normal Stock)** | `Onion, ₹35, 50kg, 0` | `Normal - Hold` | `Normal - Hold` (90.0%) | Pass |

## Failure Cases & Edge-Case Handling
1. **Unseen Vegetable Category (`Dragonfruit`):** Caught by `VALID_ITEMS` validation check; returns a clear `Input Error` instead of crashing during one-hot encoding.
2. **Negative Stock (`-5 kg`):** Blocked before inference with a `ValueError` prompt.
3. **Model Limitation (Sudden Monsoon/Festival Shock):** Because the prototype trains on a small historical sample, sudden external supply shocks (e.g., unseasonal rain spiking tomato prices overnight) require periodic retraining with live mandi data.

## How to Run
```bash
pip install pandas scikit-learn streamlit
streamlit run app.py
