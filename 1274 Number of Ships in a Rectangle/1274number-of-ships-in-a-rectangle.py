# """
# This is Sea's API interface.
# You should not implement it, or speculate about its implementation
# """
#class Sea:
#    def hasShips(self, topRight: 'Point', bottomLeft: 'Point') -> bool:
#
#class Point:
#	def __init__(self, x: int, y: int):
#		self.x = x
#		self.y = y

class Solution:
    def countShips(self, sea: 'Sea', topRight: 'Point', bottomLeft: 'Point') -> int:

        def dfs(tr, bl):
            # invalid rectangle
            if bl.x > tr.x or bl.y > tr.y:
                return 0

            # no ships in this region
            if not sea.hasShips(tr, bl):
                return 0

            # single point
            if bl.x == tr.x and bl.y == tr.y:
                return 1

            mid_x = (bl.x + tr.x) // 2
            mid_y = (bl.y + tr.y) // 2

            return (
                dfs(Point(mid_x, mid_y), Point(bl.x, bl.y)) +             # bottom-left
                dfs(Point(tr.x, mid_y), Point(mid_x + 1, bl.y)) +         # bottom-right
                dfs(Point(mid_x, tr.y), Point(bl.x, mid_y + 1)) +         # top-left
                dfs(Point(tr.x, tr.y), Point(mid_x + 1, mid_y + 1))       # top-right
            )

        return dfs(topRight, bottomLeft)