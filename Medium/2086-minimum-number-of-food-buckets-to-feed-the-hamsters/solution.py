class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        f = list(hamsters)
        found = 0
        for i in range(len(f)):
            if f[i] == "H":
                if i > 0 and f[i-1] == "f":
                    continue
                elif i < len(f)-1 and f[i+1] == ".":
                    f[i+1] = "f"
                    found += 1
                elif i > 0 and f[i-1] == ".":
                    f[i-1] = "f"
                    found += 1
                else:
                    return -1

        return found


        
