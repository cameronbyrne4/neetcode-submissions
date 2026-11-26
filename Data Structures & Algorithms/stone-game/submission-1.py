class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        bigger = 0  # Pos if even index sum is bigger
        for i in range(len(piles)):
            if i % 2 == 0:
                bigger += piles[i]
            else:
                bigger -= piles[i]
        return True
        