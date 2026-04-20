import numpy as np

class KnapsackOptimizer:
    def __init__(self, budget, purchase_prices, resale_prices):
        """
        budget: float
        purchase_prices: list/array des prix d'achat
        resale_prices: list/array des prix de revente prédits
        """
        self.budget = int(budget)  # on arrondit pour DP
        self.prices = np.array(purchase_prices, dtype=int)
        self.resale = np.array(resale_prices)
        self.n = len(self.prices)
        self.values = self.resale - self.prices  # plus-value

    def solve(self):
        # Programmation dynamique classique
        dp = np.zeros((self.n + 1, self.budget + 1), dtype=float)

        for i in range(1, self.n + 1):
            price = self.prices[i-1]
            value = self.values[i-1]
            for w in range(self.budget + 1):
                if price <= w:
                    dp[i, w] = max(dp[i-1, w], dp[i-1, w - price] + value)
                else:
                    dp[i, w] = dp[i-1, w]

        # Reconstruction des indices choisis
        selected = []
        w = self.budget
        for i in range(self.n, 0, -1):
            if dp[i, w] != dp[i-1, w]:
                selected.append(i-1)
                w -= self.prices[i-1]

        total_value = dp[self.n, self.budget]
        return selected, total_value