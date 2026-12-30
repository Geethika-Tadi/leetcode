class Solution:
    def makeGood(self, s: str) -> str:

        ans = ""

        for ch in s:
            #ascii values same letter ki upper and lower madhya diff 32 untadi so we take the ascii difference
            if ans and abs(ord(ans[-1]) - ord(ch)) == 32:
                ans = ans[:-1]
            else:
                ans += ch

        return ans


        