class Solution:
    def lookup_max(self, chars_map: dict[str, int]) -> str :
        return max(chars_map, key=chars_map.get)

    def characterReplacement(self, s: str, k: int) -> int:
        # XYYX
        if (len(s) == 0 or len(s) == 1) :
            return len(s)
        chars_map = {}
        i = j = 0
        out = 1
        while j < len(s):
            if s[j] not in chars_map :
                chars_map[s[j]] = 1
            else :
                chars_map[s[j]] += 1
            curr_max = self.lookup_max(chars_map)
            len_window = j - i + 1
            diff =  len_window - chars_map[curr_max] 
            while diff > k:
                chars_map[s[i]] -= 1
                i += 1
                curr_max = self.lookup_max(chars_map)
                len_window = j - i + 1
                diff = len_window - chars_map[curr_max]
            out = len_window if len_window > out else out
            j += 1
        return out