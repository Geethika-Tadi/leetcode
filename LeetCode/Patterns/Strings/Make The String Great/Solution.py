class Solution:
    def makeGood(self, s: str) -> str:

        ans = ""

        for ch in s:
            if ans and abs(ord(ans[-1]) - ord(ch)) == 32:/
                ans = ans[:-1]
            else:
                ans += ch

        return ans


        