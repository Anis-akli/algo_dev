import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from src.data_loader import DataLoader
from src.data_processor import DataProcessor
from src.regression import LinearRegressionScratch
from src.dynamic_optimizer import KnapsackOptimizer
from src.planning import PlanningGenerator
from src.scraper import CarScraper

# 1. Chargement du dataset CSV existant
loader = DataLoader()
df_csv = loader.load_data()
print(f"CSV: {df_csv.shape[0]} lignes")

# 2. Scraping de données supplémentaires
# Liste d'URLs (tu peux aussi charger depuis un fichier CSV)
urls = [
    "https://www.cars-data.com/en/abarth-500c-1-4-16v-t-jet-specs/2",
    "https://www.cars-data.com/en/audi-tt-roadster-1-8-5v-turbo-150hp-specs/4733",
    "https://www.cars-data.com/en/chevrolet-camaro-convertible-specs/8857",
    "https://www.cars-data.com/en/bmw-x1-sdrive18i-specs/8234",
    "https://www.cars-data.com/en/bmw-x5-3-0i-specs/8445",
    "https://www.cars-data.com/en/daihatsu-rocky-hardtop-bx-specs/11424",
    "https://www.cars-data.com/en/honda-cr-v-2-0i-ls-specs/16972",
    "https://www.cars-data.com/en/alfa-romeo-145-1-4-i-e-basis-specs/7",
    "https://www.cars-data.com/en/alfa-romeo-145-1-4-twin-spark-16v-specs/24",
    "https://www.cars-data.com/en/audi-a3-1-6-attraction-specs/1568",
    "https://www.cars-data.com/en/audi-s7-sportback-4-0-tfsi-quattro-specs/4335",
    "https://www.cars-data.com/en/audi-90-2-0-e-specs/1363",
    "https://www.cars-data.com/en/maserati-quattroporte-3-0-v6-s-specs/81995",
    "https://www.cars-data.com/en/toyota-corolla-sedan-1-8-hybrid-active-specs/162734"
]

scraper = CarScraper()
df_scraped = scraper.scrape_to_df(urls, delay=1)
print(f"Scraping: {len(df_scraped)} lignes récupérées")

# 3. Concaténation des deux sources
df_raw = pd.concat([df_csv, df_scraped], ignore_index=True)
print(f"Total après concaténation : {len(df_raw)} lignes")

# 4. Nettoyage
processor = DataProcessor(df_raw)
df_clean = processor.clean()
processor.report()

# 5. Préparation pour la régression
features = ['year', 'odometer']
target = 'price'
df_clean = df_clean.dropna(subset=features + [target])

X = df_clean[features].values
y = df_clean[target].values

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# 6. Régression from scratch
model = LinearRegressionScratch(learning_rate=0.01, n_iterations=1000)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
mse = np.mean((y_test - y_pred)**2)
print(f"MSE sur test: {mse:.2f}")
model.plot_loss(save_path="loss_curve.png")

# 7. Échantillonnage pour l'optimisation
max_cars = 1000
if len(df_clean) > max_cars:
    df_clean = df_clean.sample(n=max_cars, random_state=42)
    print(f"Optimisation sur {len(df_clean)} voitures (échantillon)")

# 8. Optimisation
purchase_prices = df_clean['price'].values
X_all = scaler.transform(df_clean[features].values)
predicted_resale = model.predict(X_all)

budget = 50000
optimizer = KnapsackOptimizer(budget, purchase_prices, predicted_resale)
selected_indices, total_gain = optimizer.solve()
print(f"Voitures sélectionnées: {len(selected_indices)}")
print(f"Gain total estimé: {total_gain:.2f} €")

# 9. Planning
planner = PlanningGenerator(selected_indices, df_clean)
schedule = planner.generate_schedule(start_date="2026-05-01")
planner.export_excel("planning_achat_revente.xlsx")

print("Projet terminé avec succès (données CSV + scraping intégrés).")