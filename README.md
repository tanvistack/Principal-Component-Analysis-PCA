
# Principal Component Analysis for Dimensionality Reduction and Data Visualization

## Project Overview

This project focuses on reducing the dimensionality of a dataset while preserving as much important information as possible.

**Principal Component Analysis (PCA)**, an unsupervised machine learning technique, is used to transform multiple correlated features into a smaller set of uncorrelated features called Principal Components.

This project applies PCA to the Breast Cancer Wisconsin dataset to reduce 30 original features into 2 principal components and visualize the transformed data.

## Dataset

**Dataset:** Breast Cancer Wisconsin Dataset

- **Source:** Scikit-learn Built-in Dataset
- **Total Records:** 569
- **Input Features:** 30
- **Target Column:** `Target`
- **Problem Type:** Dimensionality Reduction (Unsupervised Learning)

### Target Variable

- `0` – Malignant
- `1` – Benign

**Note:** Target labels are used only for visualization and are not used by PCA to learn the principal components.

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn

## Algorithm Used

### Principal Component Analysis (PCA)

Principal Component Analysis is an unsupervised machine learning technique used for dimensionality reduction.

It transforms the original features into new features called Principal Components, which capture the maximum possible variance in the dataset.

The first principal component captures the highest variance, followed by the second principal component.

This project uses PCA to reduce the original 30 features into 2 principal components for visualization.

## Project Workflow

1. Import required libraries.
2. Load the Breast Cancer dataset using Scikit-learn.
3. Explore the dataset.
4. Perform Exploratory Data Analysis (EDA).
5. Check missing values.
6. Separate independent and dependent variables.
7. Apply feature standardization using StandardScaler.
8. Apply Principal Component Analysis.
9. Calculate explained variance ratio.
10. Calculate cumulative explained variance.
11. Select 2 principal components.
12. Transform the original dataset.
13. Visualize the reduced-dimensional data.

## Model Evaluation

The following measures are used to understand PCA performance:

- Explained Variance Ratio
- Cumulative Explained Variance
- Number of Selected Components
- Total Variance Retained
- Dimensionality Reduction

## Visualizations

- Class Distribution
- Scree Plot
- Cumulative Explained Variance Plot
- PCA 2D Scatter Plot

## Project Structure

```text
principal-component-analysis-using-pca/
│
├── pca_project.py
├── requirements.txt
├── README.md
│
└── output/
    ├── scree_plot.png
    ├── explained_variance.png
    └── pca_visualization.png
```

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
```

### Step 2: Navigate to the Project Folder

```bash
cd principal-component-analysis-using-pca
```

### Step 3: Install Required Libraries

```bash
pip install numpy pandas matplotlib seaborn scikit-learn
```

### Step 4: Run the Project

```bash
python pca_project.py
```

## Project Output

The project displays:

- Dataset analysis and information.
- Original dataset dimensions.
- Standardized feature values.
- Explained variance ratio.
- Cumulative explained variance.
- Reduced dataset with 2 principal components.
- PCA scatter plot.
- Total variance retained after dimensionality reduction.

## Future Improvements

- Experiment with different numbers of principal components.
- Apply PCA to other datasets.
- Compare PCA with other dimensionality reduction techniques such as t-SNE and SVD.
- Combine PCA with Logistic Regression and SVM.
- Build an interactive PCA visualization using Streamlit.

## Learning Outcomes

- Understanding Principal Component Analysis.
- Learning dimensionality reduction.
- Understanding covariance matrices.
- Understanding eigenvalues and eigenvectors.
- Learning explained variance and cumulative variance.
- Applying feature standardization.
- Visualizing high-dimensional data in two dimensions.
- Understanding unsupervised machine learning techniques.

## Note

This project is developed for educational purposes and demonstrates dimensionality reduction and data visualization. PCA itself does not perform classification or medical diagnosis.

## Author

**Tanvi**

BCA – Artificial Intelligence and Data Science

---

If you find this project interesting, consider giving the repository a ⭐.
