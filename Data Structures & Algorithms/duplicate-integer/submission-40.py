class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # check not empty list
        if not nums:
            return False
        
        # one pass, save in set and check if in
        seen = set()
        for n in nums:
            if n in seen:
                return True
            else:
                seen.add(n)

        return False