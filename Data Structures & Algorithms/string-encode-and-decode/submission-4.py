class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""

        for strng in strs:
            result += str(len(strng)) + "#" + strng
        return result

    def decode(self, s: str) -> List[str]:
        result, i = [] , 0

        while i < len(s): #while the index is less than input string length
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            result.append(s[j + 1: j + 1 + length])
            i = j + 1 + length
        
        return result
