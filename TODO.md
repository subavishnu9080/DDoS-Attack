# TODO: Fix Mistakes in src/main.py

- [ ] Update `train_model` function to accept `model_type` parameter and instantiate the correct model (RandomForest, SVM, or Neural Network) based on it.
- [ ] Update `preprocess_data` function to drop categorical string columns ('source_ip', 'dest_ip', 'protocol') since scikit-learn models can't handle them.
- [ ] Remove the redundant `joblib.dump(model, 'models/ddos_detector.pkl')` at the end of the main block.
