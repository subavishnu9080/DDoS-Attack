# DDoS Attack Detection Project

This project implements machine learning-based DDoS attack detection using Python, based on the comprehensive systematic review of state-of-the-art approaches for detecting, preventing, and mitigating DDoS attacks in cloud environments.

## Project Objective

The primary objective of this project is to develop an effective, automated solution for detecting malicious network activity in cloud environments using various machine learning algorithms. The project aims to:

- Provide accurate detection of DDoS attacks to distinguish between normal network traffic and malicious activity
- Implement multiple ML algorithms (Random Forest, SVM, Neural Networks) for comparative analysis
- Support both synthetic and real-world datasets (e.g., CICIDS2017)
- Create a modular, scalable system for cloud security enhancement
- Minimize service disruptions and data breaches through proactive defense mechanisms

## Project Overview

This systematic review examines cutting-edge strategies for combating Distributed Denial of Service (DDoS) attacks in cloud environments, addressing a critical gap in recent literature. Through analysis of 117 relevant papers published between 2020-2024, the project proposes a framework for identifying, preventing, and mitigating DDoS threats specifically tailored to cloud infrastructures.

### Key Components:
- **Detection**: Real-time anomaly identification using ML/DL techniques
- **Prevention**: Proactive measures to block attack patterns
- **Mitigation**: Response strategies to minimize impact during attacks

### Technical Approach:
The system preprocesses network traffic features (packet counts, byte counts, protocols, etc.), trains multiple ML models, and evaluates their performance using classification metrics. The modular design allows for easy integration of new detection methods and datasets.

### Expected Outcomes:
- High-accuracy DDoS detection models
- Comparative analysis of ML vs DL approaches
- Scalable cloud security framework
- Reduced false positives and improved response times

## Project Structure

- `data/`: Contains datasets for training and testing
- `models/`: Saved trained models
- `notebooks/`: Jupyter notebooks for data analysis and experimentation
- `src/`: Source code for the detection system

## Datasets

### Synthetic Dataset
A synthetic dataset is generated using `src/generate_dataset.py`. Run it to create `data/ddos_dataset.csv`.

### CICIDS2017 Dataset
For real-world data, use the CICIDS2017 dataset:

1. Download from: https://www.unb.ca/cic/datasets/ids-2017.html
2. Extract the CSV files to `data/` directory
3. The code is configured to handle CICIDS2017's 'Label' column

## Installation

1. Install dependencies: `pip install -r requirements.txt`
2. Generate synthetic data: `python src/generate_dataset.py`
3. Run the main script: `python src/main.py`
4. Or use the notebook: `jupyter notebook notebooks/ddos_analysis.ipynb`

## Usage

- Modify `src/main.py` to point to your dataset
- Adjust preprocessing and model parameters as needed
- Use the notebook for exploratory data analysis

## Model

Currently uses RandomForest classifier. Can be extended to other ML algorithms.
