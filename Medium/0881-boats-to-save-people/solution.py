class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people.sort()
        s=0
        e=len(people)-1
        b=0
        while(s<=e):
            if (s!=e and people[e]+people[s]<=limit):
                e-=1
                s+=1
                b+=1
            elif(people[e]<=limit):
                e-=1
                b+=1
        return b
