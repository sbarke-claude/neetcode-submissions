# Time:  O(n log n), n = number of cars (sorting dominates the O(n) loop)
# Space: O(n) for the sorted pairs and the stack
#
# Interview note: good to present as optimal. Possible tidy-up: loop over
# (pos, spd) pairs instead of indexing cars[i].
# NEEDS PRACTICE SOON: solved after watching the solution video.
# Redo from a blank editor around 28 Dec 2026 and 4 Jan 2027.
# Asked at: Google, Microsoft, Amazon | Watch: Meta, PhonePe
# (my assessment, not a guarantee; company tags are user-reported)

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        fleet = []

        for i in range(len(cars)):

            tor = (target-cars[i][0])/cars[i][1]
            fleet.append(tor)
            if len(fleet)>=2 and fleet[-1]<=fleet[-2]:
                fleet.pop()

        return len(fleet)
