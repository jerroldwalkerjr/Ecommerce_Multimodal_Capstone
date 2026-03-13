# Model Report

## Regression (star_rating)

| Model | MSE | RMSE | R2 |
|---|---|---|---|
| LinearRegression | 0.547 | 0.740 | 0.723 |
| Ridge | 0.505 | 0.711 | 0.745 |
| Lasso | 0.775 | 0.880 | 0.609 |

## Classification (sentiment)

| Model | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| LogisticRegression | 0.773 | 0.741 | 0.773 | 0.729 |
| DecisionTree | 0.829 | 0.827 | 0.829 | 0.828 |
| RandomForest | 0.879 | 0.885 | 0.879 | 0.861 |
| NaiveBayes | 0.292 | 0.684 | 0.292 | 0.297 |
| KNN | 0.687 | 0.636 | 0.687 | 0.653 |
