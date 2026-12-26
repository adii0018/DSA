class Solution:
    def toggleLightBulbs(self, bulbs):
        result = []

        for bulb in bulbs:
            if bulb in result:
                result.remove(bulb)
            else:
                result.append(bulb)

        return sorted(result)