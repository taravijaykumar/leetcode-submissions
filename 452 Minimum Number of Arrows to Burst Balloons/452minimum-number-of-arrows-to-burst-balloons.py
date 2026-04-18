class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points.sort(key=lambda x: x[0])
        print(points)

        arrows = 1
        xend = points[0][1]

        for p in points[1:]:
            if p[0] <= xend:
                xend = min(xend, p[1])
            else:
                arrows += 1
                xend = p[1]

        return arrows