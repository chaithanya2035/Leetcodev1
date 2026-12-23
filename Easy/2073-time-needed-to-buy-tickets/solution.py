class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        time = 0
        while tickets[k] != 0:
            for i in range(len(tickets)):
                if tickets[i] == 0:
                    continue
                else:
                    time += 1
                    tickets[i] -= 1
                    
                if tickets[k] == 0:
                    break
        return time

        
