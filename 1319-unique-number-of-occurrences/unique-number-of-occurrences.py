class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        mpp = {}
        st = set()

        for num in arr:
            if num in mpp:
                mpp[num] += 1
            else:
                mpp[num] = 1
        
        # for key, value in mpp.items():
        for value in mpp.values():
            if value in st:
                return False
            
            st.add(value)
        
        return True