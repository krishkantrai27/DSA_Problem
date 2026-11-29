class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        
        low = 1
        high = max(piles)
        
        while low < high :
            mid = low + (high - low) // 2 
            hour = 0 
            for i in piles :
                hour += (i + mid -1) // mid 
            
            if hour <= h :
                high = mid
            else :
                low = mid + 1
        

        return low
        