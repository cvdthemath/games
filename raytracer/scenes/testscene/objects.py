from linearalg import *
class wall:
    def __init__(self, matrix, color):
        self.matrix4=matrix
        self.type="flat"
        self.color=color
        self.darkcolor=(color[0]>>1, color[1]>>1, color[2]>>1)
    def intersect2(self, localpos: vector2, backface: bool):
        if abs(x:=localpos.x)<=1 and abs(y:=localpos.y)<=1:
            if x%0.5<0.04 or y%0.5<0.04: return self.darkcolor
            return self.color
        return
class sphere:
    def __init__(self, posx, posy, posz):
        self.matrix4=posmatrix(vector3(posx, posy, posz))
        self.type="complex"
    def intersect(self, localray: ray):
        r=(localray.origin.x*localray.direction.x+localray.origin.y*localray.direction.y+localray.origin.z*localray.direction.z)
        delta=r**2-(localray.direction.x**2+localray.direction.y**2+localray.direction.z**2)*(localray.origin.x**2+localray.origin.y**2+localray.origin.z**2-1)
        if delta<0: return
        delta=math.sqrt(delta)
        if -r+delta<=0: return
        if -r-delta>0: return -r-delta, (255, 255, 255)
        return -r+delta, (255, 255, 255)
transform1=scalematrix(2)*posmatrix(vector3(0, 0, 1))
def objects(): return (wall(transform1, (255, 0, 255)),
                       wall(eulerrotatematrix(0, math.pi/2, 0)*transform1, (255, 0, 0)),
                       wall(eulerrotatematrix(0, -math.pi/2, 0)*transform1, (255, 255, 0)),
                       wall(eulerrotatematrix(math.pi/2, 0, 0)*transform1, (0, 255, 0)),
                       wall(eulerrotatematrix(-math.pi/2, 0, 0)*transform1, (0, 255, 255)),
                       wall(eulerrotatematrix(0, math.pi, 0)*transform1, (0, 0, 255)),
                       )