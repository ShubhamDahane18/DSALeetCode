class Solution:
    def decodeString(self, s: str) -> str:
        
        currStr = ""
        currNum = 0

        strSt = []
        numSt = []

        for ch in s:

            if ch.isdigit():
                currNum = currNum * 10 + int(ch)
            
            elif ch.isalpha():
                currStr += ch
            
            elif ch == '[':
                strSt.append(currStr)
                numSt.append(currNum)

                currStr = ""
                currNum = 0
            
            elif ch == ']':
                # repeat = numSt[-1]
                # numSt.pop()

                # prevStr = strSt[-1]
                # strSt.pop()

                repeat = numSt.pop()
                prevStr = strSt.pop()

                currStr = prevStr + (currStr * repeat)
        
        return currStr