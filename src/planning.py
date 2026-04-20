# src/planning.py
import pandas as pd

class PlanningGenerator:
    def __init__(self, selected_indices, data_df):
        self.selected = selected_indices
        self.df = data_df.iloc[selected_indices].copy()

    def generate_schedule(self, start_date="2026-05-01"):
        dates = pd.date_range(start=start_date, periods=len(self.selected), freq='D')
        self.df['purchase_date'] = dates[:len(self.selected)]
        self.df['resale_date'] = self.df['purchase_date'] + pd.Timedelta(days=30)
        return self.df

    def export_csv(self, filename="planning_achat_revente.csv"):
        self.df.to_csv(filename, index=False)
        print(f"Planning exporté en CSV : {filename}")

    def export_excel(self, filename="planning_achat_revente.xlsx"):
        # Garde seulement les colonnes utiles pour la lisibilité
        colonnes_utiles = ['title', 'price', 'year', 'odometer', 'purchase_date', 'resale_date']
        colonnes_existantes = [col for col in colonnes_utiles if col in self.df.columns]
        df_export = self.df[colonnes_existantes].copy()
        df_export.to_excel(filename, index=False, sheet_name="Planning")
        print(f"Planning exporté en Excel : {filename}")