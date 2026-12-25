
class Solution:
    def flipLights(self, n, presses):
        seen = set()

        for mask in range(16):
            b1 = (mask >> 0) & 1
            b2 = (mask >> 1) & 1
            b3 = (mask >> 2) & 1
            b4 = (mask >> 3) & 1

            total = b1 + b2 + b3 + b4

            if total <= presses and (presses - total) % 2 == 0:
                bulbs = []

                for i in range(1, min(n, 6) + 1):
                    on = 1

                    if b1:
                        on ^= 1
                    if b2 and i % 2 == 0:
                        on ^= 1
                    if b3 and i % 2 == 1:
                        on ^= 1
                    if b4 and i % 3 == 1:
                        on ^= 1

                    bulbs.append(on)

                seen.add(tuple(bulbs))

        return len(seen)
