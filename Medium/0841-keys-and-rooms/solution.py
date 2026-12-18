class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        q = [0]
        v = [0]
        # nodes = [0]

        while q:
            val = q.pop(0)
            for i in rooms[val]:
                if i not in v:
                    q.append(i)
                    v.append(i)

        return len(v) == len(rooms)       
