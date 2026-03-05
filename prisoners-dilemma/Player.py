import random
from typing import List, Dict

class Player:
    def __init__(self, strat: str, rng: random.Random = None):
        self.strategy = strat  # 'C', 'D', 'R', 'TFT', 'GT' (Generous TFT)
        self.reset()
        self.rng = rng or random.Random()

    def reset(self):
        # Reset memory used in a single contest
        self.history: List[str] = []  # own moves
        self.opp_history: List[str] = []  # opponent moves

    def move(self) -> str:
        s = self.strategy
        if s == 'C':
            return 'C'
        if s == 'D':
            return 'D'
        if s == 'R':
            # Random: C with p=0.5
            return 'C' if self.rng.random() < 0.5 else 'D'
        if s == 'TFT':
            # Tit for tat: start with C, then copy opponent's last move
            if not self.opp_history:
                return 'C'
            return self.opp_history[-1]
        if s == 'GT':
            # Generous TFT: like TFT but if opponent defected last, cooperate with prob 0.3
            if not self.opp_history:
                return 'C'
            if self.opp_history[-1] == 'C':
                return 'C'
            # opponent defected last turn
            return 'C' if self.rng.random() < 0.3 else 'D'
        
        # default
        return 'C'

    def record(self, my_move: str, opp_move: str):
        self.history.append(my_move)
        self.opp_history.append(opp_move)