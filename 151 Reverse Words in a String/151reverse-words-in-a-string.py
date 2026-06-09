class Solution:
    def reverseWords(self, s: str) -> str:

        word_list = s.split()
        left = 0
        right = len(word_list) - 1
        
        while left < right:
            word_list[left], word_list[right] = word_list[right], word_list[left]
            left, right = left + 1, right -1
            
        return " ".join(word_list)
    
    
    
    
    
        