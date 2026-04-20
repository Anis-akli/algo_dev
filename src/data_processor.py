import pandas as pd

class DataProcessor:
    def __init__(self, df):
        self.df = df.copy()
        self.initial_len = len(df)

    def clean(self):
        # Conversion numérique
        self.df['price'] = pd.to_numeric(self.df['price'], errors='coerce')
        self.df['year'] = pd.to_numeric(self.df['year'], errors='coerce')
        self.df['odometer'] = pd.to_numeric(self.df['odometer'], errors='coerce')

        # Suppression des valeurs manquantes
        self.df = self.df.dropna(subset=['price', 'year', 'odometer'])

        # Filtrage des outliers
        self.df = self.df[(self.df['price'] > 500) & (self.df['price'] < 100000)]
        self.df = self.df[(self.df['year'] >= 1980) & (self.df['year'] <= 2026)]
        self.df = self.df[(self.df['odometer'] >= 0) & (self.df['odometer'] < 500000)]

        # Ajout d'une colonne car_age
        self.df['car_age'] = 2026 - self.df['year']
        return self.df

    def report(self):
        print(f"Lignes initiales: {self.initial_len}")
        print(f"Lignes finales: {len(self.df)}")
        print(f"Supprimées: {self.initial_len - len(self.df)}")
        return self.df