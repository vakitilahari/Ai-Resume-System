import pandas as pd

class ScoringSystem:
    def rank_candidates(self, results):
        df = pd.DataFrame(results)
        df = df.sort_values(by="Score (%)", ascending=False)
        return df
