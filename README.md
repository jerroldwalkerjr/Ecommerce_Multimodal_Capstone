# Capstone - E-commerce Reviews + Images + Videos

## Overview
This project combines text, image, and video pipelines on e-commerce data to:
- predict star ratings (regression)
- classify review sentiment (classification)
- extract buyer insights with RAG (retrieval-augmented generation)
- classify product images and auto-annotate with YOLO
- build a video baseline using pretrained ResNet features

## Data
- Amazon apparel reviews: `amazon_reviews_us_Apparel_v1_00.csv`
- Product images: `Ecommerce_Images/`
- Videos: `Videos_datasets/` (includes `train.csv`, `test.csv`, and `train/` clips)

Due to GitHub file size limits, the dataset is not included in this repository.

Download it here: 
https://drive.google.com/drive/folders/1sAS_U76CyREDaT4QdCb-1T5J_sHZ1InU?usp=sharing

Unzip the folder & place the dataset anywhere within the root project folder!

## Pipeline (notebooks)
1. `notebooks/01_preprocessing_eda.ipynb` - data audit, preprocessing, EDA, feature engineering
2. `notebooks/02_ml_models.ipynb` - traditional ML for rating + sentiment
3. `notebooks/03_deep_learning.ipynb` - Keras + PyTorch baselines
4. `notebooks/05_cv_images.ipynb` - image classification + YOLO auto-annotation
5. `notebooks/06_video_pipeline.ipynb` - video feature extraction + baseline classifier
6. `notebooks/04_rag.ipynb` - RAG summarization + insights

## Results Snapshot
Regression (star rating): best model by R2 is **Ridge** (R2 0.745, RMSE 0.711).
Classification (sentiment): best model by F1 is **RandomForest** (F1 0.861, accuracy 0.879).

Full metrics are in `outputs/reports/`.

## Setup
- Python 3.11+ recommended
- Install dependencies: pandas, numpy, scikit-learn, tensorflow, torch, torchvision, faiss-cpu, imbalanced-learn, opencv-python, openai

## How to Reproduce
1. Place datasets in the expected paths from the Config section below.
2. Run notebooks in the pipeline order above.
3. Verify outputs in `outputs/` and reports in `outputs/reports/`.
4. For faster runs, set `project.sample_frac` or `project.max_rows` in `configs/config.yaml`.

## Config
- Central config at `configs/config.yaml`
- Set `OPENAI_API_KEY` in your environment or in a `.env` file for the RAG notebook

## Outputs
- `outputs/processed`: cleaned data
- `outputs/figures`: plots
- `outputs/models`: saved models
- `outputs/reports`: metrics + report

## Notes / Limitations
- The video baseline currently evaluates on a train/validation split of `train.csv`, not the official `test.csv`. This can inflate accuracy; evaluate on `test.csv` for a true holdout score.
