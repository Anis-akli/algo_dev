import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# 1. Chargement
df = pd.read_csv(r"C:\Users\boudi\OneDrive\Bureau\Algo_Dev\Data\raw\cars.csv")

# 2. Informations générales
print("Shape:", df.shape)
print("\nColonnes:", list(df.columns))
print("\nTypes:\n", df.dtypes)
print("\nValeurs manquantes:\n", df.isnull().sum())
print("\nPourcentage manquant:\n", df.isnull().sum() / len(df) * 100)

# 3. Statistiques descriptives
numeric_cols = df.select_dtypes(include=[np.number]).columns
print("\nStatistiques descriptives:\n", df[numeric_cols].describe().round(2))

# 4. Détection des outliers (méthode IQR)
for col in numeric_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    outliers = df[(df[col] < lower) | (df[col] > upper)]
    print(f"\nOutliers dans {col}: {len(outliers)} ({len(outliers)/len(df)*100:.2f}%)")
    print(f"  Limites: [{lower:.2f}, {upper:.2f}]")

# 5. Nettoyage (optionnel : supprime les outliers sur toutes les colonnes numériques)
df_clean = df.copy()
for col in numeric_cols:
    Q1 = df_clean[col].quantile(0.25)
    Q3 = df_clean[col].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    df_clean = df_clean[(df_clean[col] >= lower) & (df_clean[col] <= upper)]

print(f"\nAvant nettoyage: {len(df)} lignes")
print(f"Apres nettoyage: {len(df_clean)} lignes")
print(f"Lignes supprimees: {len(df) - len(df_clean)}")

# 6. Visualisations (histogrammes + boxplots)
if len(numeric_cols) > 0:
    fig, axes = plt.subplots(2, len(numeric_cols), figsize=(15, 8))
    for i, col in enumerate(numeric_cols):
        df[col].hist(ax=axes[0, i], bins=30, edgecolor='black')
        axes[0, i].set_title(f'Histogramme {col}')
        df.boxplot(column=col, ax=axes[1, i])
        axes[1, i].set_title(f'Boxplot {col}')
    plt.tight_layout()
    plt.show()

# 7. Matrice de corrélation
if len(numeric_cols) >= 2:
    plt.figure(figsize=(10, 6))
    sns.heatmap(df[numeric_cols].corr(), annot=True, cmap='coolwarm', fmt='.2f')
    plt.title("Matrice de correlation")
    plt.show()