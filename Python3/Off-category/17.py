from typing import List

class Solution:
    letter_map = {
        '2': set(['a','b','c']),
        '3': set(['d','e','f']),
        '4': set(['g','h','i']),
        '5': set(['j','k','l']),
        '6': set(['m','n','o']),
        '7': set(['p','q','r','s']),
        '8': set(['t','u','v']),
        '9': set(['w','x','y','z']),
    }
    output = set()

    def rec(self, digits: str, possibility: str):
        if not digits: 
            self.output.add(possibility)
            return
        
        for c in self.letter_map[digits[0]]:
            self.rec(digits[1:], possibility+c)

    def letterCombinations(self, digits: str) -> List[str]:
        self.rec(digits, "")
        temp_set = self.output.copy()
        self.output.clear()
        return list(temp_set)