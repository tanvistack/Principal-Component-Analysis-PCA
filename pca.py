import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
data=load_breast_cancer()
X=pd.DataFrame(
    data.data,
    columns=data.feature_names
)
y=data.target
print("Dataset Shape:", X.shape)
print("\nFirst Five Rows:")
print(X.head())
print("\nMissing Values:")
print(X.isnull().sum().sum())
print("\nStatistical Summary:")
print(X.describe())

scaler=StandardScaler()
X_scaled=scaler.fit_transform(X)
print("Scaled Dataset Shape:",X_scaled.shape)

pca=PCA()
X_pca=pca.fit_transform(X_scaled)
print("PCA dataset shape:",X_pca.shape)

print("Explained Variance Ratio:")
print(explained_variance)=pca.explained_variance_ratio_
print("Explained Variance Ratio:")
print(explained_variance)
print("Cummulative Explained Variance:")
print(np.cumsum(explained_variance))

plt.figure(figsize=(8,5))
plt.plot(
    range(1,len(explained_variance)+1),
    explained_variance,
    marker='o'
)
plt.xlabel("Principal Components")
plt.ylabel("Explained Variance Ratio")
plt.title("PCA Scree Plot")
plt.grid()
plt.show()

cummulative_variance=np.cumsum(explained_variance)
plt.figure(figsize=(8,5))
plt.plot(
    range(1,len(cummulative_variance)+1),
    cummulative_variance,
    marker='o'
)
plt.axhline(y=0.95,linestyle='--',label='95% variance')
plt.xlabel("Number Of Components")
plt.ylabel("Cummulative Explained variance")
plt.title("Cummulative Explained variance")
plt.legend()
plt.grid()
plt.show()

pca_2=PCA(n_components=2)
X_reduced=pca_2.fit_transform(X_scaled)
print("Reduced Dataset Shape:",X_reduced.shape)
print("Variance Retained:")
print(pca_2.explained_variance_ratio_.sum()*100,"%")

pca_df=pd.DataFrame(
    X_reduced,
    columns=['PC1','PC2']
)
pca_df['Target']=y
pca_df['Diagnosis']=pd.Series(y).map({
    0:'Malignant',
    1:'Benign'
})
print("Reduced Dataset:")
print(pca_df.head())

plt.figure(figsize=(9,6))
sns.scatterplot(
    data=pca_df,
    x='PC1',
    y='PC2',
    hue='Diagnosis',
    palette='Set1',
    s=60
)
plt.title("PCA- Breast Cancer Dataset")
plt.xlabel("Principal Components 1")
plt.xlabel("Principal Components 2")
plt.grid()
plt.show() 

print("======PCA RESULTS=======")
print("Original Features:", X.shape[1])
print("Reduced Features:", X_reduced.shape[1])
print("Information Retained:",round(pca_2.explained_variance_ratio_.sum()*100 ,2),"%")
