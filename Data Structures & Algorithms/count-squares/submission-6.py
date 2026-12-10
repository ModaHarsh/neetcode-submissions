class CountSquares:

    def __init__(self):
        self.hashMap = {}

    def add(self, point: List[int]) -> None:
        point = (point[0], point[1])
        self.hashMap[point] = self.hashMap.setdefault(point, 0) + 1
        return None


    ## what do I do if query point already exists---easy 
    ## we ignore it because that will not constitue in the square formation anyways

    def count(self, point: List[int]) -> int:
        res = 0
        qx, qy = point[0], point[1]
        for key, value in self.hashMap.items():
            x, y = key[0], key[1]
            prev = 1
            if x == qx and y == qy:
                continue
            if abs(x - qx) == abs(y - qy):
                if (qx, y) in self.hashMap and (x, qy) in self.hashMap:
                    if value != 1:
                        prev = prev + (value - 1)*prev
                    if self.hashMap[(qx,y)] != 1:
                        prev = prev + (self.hashMap[(qx, y)]-1) * prev
                    if self.hashMap[(x, qy)] != 1:
                        prev = prev + (self.hashMap[(x, qy)]-1) * prev
                    res += prev
                else:
                    continue
        return res

                
            
        
