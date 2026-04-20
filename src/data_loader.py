import pandas as pd

class DataLoader:
    def __init__(self, path: str = None):
        # Chemin par défaut si non fourni
        if path is None:
            self.path = r"C:/Users/boudi/OneDrive/Bureau/Algo_Dev/Data/raw/cars.csv"
        else:
            self.path = path

    def load_data(self):
        df = pd.read_csv(self.path)
        print(f"Données chargées : {df.shape}")
        return df