import sys, math
main=sys.modules["__main__"]
class testobject: #disc translated to (0, 0, 1)
    def __init__(self):
        self.matrix4=main.posmatrix(main.vector3(0, 0, 1))
        self.inversematrix4=main.posmatrix(main.vector3(0, 0, -1))
        self.type="flat"
    def intersect2(self, localpos: main.vector2, backface: bool):
        if localpos.x**2+localpos.y**2<=1:
            if backface: return (255, 0, 0)
            return (225, 225, 225)
        return
class complexobject: #unit sphere translated to (0, 0, 2)
    def __init__(self):
        self.matrix4=main.posmatrix(main.vector3(0, 0, 2))
        self.inversematrix4=main.posmatrix(main.vector3(0, 0, -2))
        self.type="complex"
    def intersect(self, localray: main.ray):
        r=(localray.origin.x*localray.direction.x+localray.origin.y*localray.direction.y+localray.origin.z*localray.direction.z)
        delta=r**2-(localray.direction.x**2+localray.direction.y**2+localray.direction.z**2)*(localray.origin.x**2+localray.origin.y**2+localray.origin.z**2-1)
        if delta<0: return
        delta=math.sqrt(delta)
        if -r+delta<=0: return
        if -r-delta>0: return (dist:=(-r-delta), (shade:=(255-int(dist*100)), shade, shade))
        return (dist:=(-r+delta), (shade:=(255-int(dist*100)), shade, shade)) #returns (distance, color) or None
def objects(): return (testobject(), complexobject())