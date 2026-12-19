class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        
        check = ""

        for word in words:

            check += word

            if check == s:
                return True
            
            if len(check) >= len(s):
                return False
        
        return False