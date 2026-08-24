class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}  # Stores the index of characters
        start = 0  # Left boundary of the window
        max_length = 0  # Longest substring length
        
        for i, char in enumerate(s):
            if char in seen and seen[char] >= start:
                # Move start to the right of the last occurrence
                start = seen[char] + 1
            
            # Update the index of the character
            seen[char] = i
            
            # Update max_length
            max_length = max(max_length, i - start + 1)
        
        return max_length