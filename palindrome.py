class Solution:
    def isPalindrome(self, x: int) -> bool:
      s=str(x)
      x=s[::-1]
      if s==x:
        return True
      else:
        return False 
