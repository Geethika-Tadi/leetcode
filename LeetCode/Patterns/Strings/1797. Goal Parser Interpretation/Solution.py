class Solution:
    def interpret(self, command: str) -> str:
       r1=command.replace("()","o")
       r2=r1.replace("(al)","al")
       return r2