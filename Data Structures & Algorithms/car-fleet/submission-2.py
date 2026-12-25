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
