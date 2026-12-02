import random
import numpy as np

class Gamemaster:
    map = np.zeros((5, 5), dtype=np.uint8)

    def __init__(self, num_players):
        self.num_players = num_players