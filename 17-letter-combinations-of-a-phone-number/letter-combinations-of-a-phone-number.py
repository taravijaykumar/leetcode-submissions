class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        letters = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }

        if not digits:
            return []
        

        def backtrack(index, path):
            # print(index, path, combos)
            if len(path) == len(digits):
                combos.append("".join(path))
                return

            for letter in letters[digits[index]]:
                path.append(letter)
                backtrack(index + 1, path)
                path.pop()

        
        combos = []
        backtrack(0, [])
        return combos