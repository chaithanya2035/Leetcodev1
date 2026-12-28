class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)

        illu = [0] * (n + 1)
        bulbs = 0

        for i in range(n):
            if lights[i] > 0:
                v = lights[i]

                left = max(0, i - v)
                right = min(n - 1, i + v)

                illu[left] += 1
                illu[right + 1] -= 1

        for i in range(1, n):
            illu[i] += illu[i - 1]

        i = 0

        while i < n:
            if illu[i] == 0:
                j = i
                count = 0

                while j < n and illu[j] == 0:
                    j += 1
                    count += 1

                bulbs += (count + 2) // 3
                i = j

            else:
                i += 1

        return bulbs
