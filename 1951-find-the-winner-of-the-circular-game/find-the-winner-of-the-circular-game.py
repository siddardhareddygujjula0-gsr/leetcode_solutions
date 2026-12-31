class Solution:
    def findTheWinner(self, n: int, k: int) -> int:
        fnd = list(range(1,n+1))
        index = 0
        while len(fnd)>1:
            index = (index + k-1)%len(fnd)
            fnd.pop(index)
        return fnd[0]
  