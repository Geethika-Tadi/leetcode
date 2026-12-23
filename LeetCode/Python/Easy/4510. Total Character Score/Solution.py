class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        freq={}
        for ch in word:
            freq[ch]=freq.get(ch,0)+1
        score=0
        for i in range(len(chars)):
            score+=min(freq.get(chars[i],0),limits[i])
        return score
        