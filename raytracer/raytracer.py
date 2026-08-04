import pygame, sys, os, importlib, math, cProfile, pstats
from dataclasses import dataclass
if getattr(sys, "frozen", False): BASE_DIR=os.path.dirname(sys.executable)
else: BASE_DIR=os.path.dirname(os.path.abspath(__file__))
MOD_DIR=os.path.join(BASE_DIR, "scenes")
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)
pygame.init()
pygame.font.init()
pygame.mixer.init()
w=pygame.display.set_mode((800, 600))
pygame.display.set_caption("raytracer")
clock=pygame.time.Clock()
running=True
font=pygame.font.SysFont(None, 60)
@dataclass(frozen=True)
class vector2:
    x: float
    y: float
    def __add__(self, other):
        if isinstance(other, vector2): return vector2(self.x+other.x, self.y+other.y)
        return NotImplemented
    def __sub__(self, other):
        if isinstance(other, vector2): return vector2(self.x-other.x, self.y-other.y)
        return NotImplemented
    def __mul__(self, other):
        if isinstance(other, int) or isinstance(other, float): return vector2(self.x*other, self.y*other)
        return NotImplemented
    def __rmul__(self, other):
        if isinstance(other, int) or isinstance(other, float): return vector2(self.x*other, self.y*other)
        return NotImplemented
    def __truediv__(self, other):
        if isinstance(other, int) or isinstance(other, float): return vector2(self.x/other, self.y/other)
        return NotImplemented
@dataclass(frozen=True)
class vector3:
    x: float
    y: float
    z: float
    def __add__(self, other):
        if isinstance(other, vector3): return vector3(self.x+other.x, self.y+other.y, self.z+other.z)
        return NotImplemented
    def __sub__(self, other):
        if isinstance(other, vector3): return vector3(self.x-other.x, self.y-other.y, self.z-other.z)
        return NotImplemented
    def __mul__(self, other):
        if isinstance(other, int) or isinstance(other, float): return vector3(self.x*other, self.y*other, self.z*other)
        return NotImplemented
    def __rmul__(self, other):
        if isinstance(other, int) or isinstance(other, float): return vector3(self.x*other, self.y*other, self.z*other)
        return NotImplemented
    def __truediv__(self, other):
        if isinstance(other, int) or isinstance(other, float): return vector3(self.x/other, self.y/other, self.z/other)
        return NotImplemented
    def normalize(self):
        scale=math.sqrt(self.x**2+self.y**2+self.z**2)
        return vector3(self.x/scale, self.y/scale, self.z/scale)
@dataclass(frozen=True)
class vector4:
    x: float
    y: float
    z: float
    w: float
    def __add__(self, other):
        if isinstance(other, vector4): return vector4(self.x+other.x, self.y+other.y, self.z+other.z, self.w+other.w)
        return NotImplemented
    def __sub__(self, other):
        if isinstance(other, vector4): return vector4(self.x-other.x, self.y-other.y, self.z-other.z, self.w-other.w)
        return NotImplemented
    def __mul__(self, other):
        if isinstance(other, int) or isinstance(other, float): return vector4(self.x*other, self.y*other, self.z*other, self.w*other)
        return NotImplemented
    def __rmul__(self, other):
        if isinstance(other, int) or isinstance(other, float): return vector4(self.x*other, self.y*other, self.z*other, self.w*other)
        return NotImplemented
    def __truediv__(self, other):
        if isinstance(other, int) or isinstance(other, float): return vector4(self.x/other, self.y/other, self.z/other, self.w/other)
        return NotImplemented
    def normalize(self):
        scale=math.sqrt(self.x**2+self.y**2+self.z**2+self.w**2)
        return vector4(self.x/scale, self.y/scale, self.z/scale, self.w/scale)
@dataclass(frozen=True)
class matrix4: # x   y   z   w
    x: vector4 #x.x y.x z.x w.x
    y: vector4 #x.y y.y z.y w.y
    z: vector4 #x.z y.z z.z w.z
    w: vector4 #x.w y.w z.w w.w
    def __mul__(self, other):
        if isinstance(other, vector4):
            return vector4(
                self.x.x*other.x+self.y.x*other.y+self.z.x*other.z+self.w.x*other.w,
                self.x.y*other.x+self.y.y*other.y+self.z.y*other.z+self.w.y*other.w,
                self.x.z*other.x+self.y.z*other.y+self.z.z*other.z+self.w.z*other.w,
                self.x.w*other.x+self.y.w*other.y+self.z.w*other.z+self.w.w*other.w
            )
        if isinstance(other, matrix4):
            return matrix4(
                self*other.x,
                self*other.y,
                self*other.z,
                self*other.w
            )
        return NotImplemented
    def determinant(self):
        return (
            self.x.x*(self.y.y*self.z.z*self.w.w+self.y.z*self.z.w*self.w.y+self.y.w*self.z.y*self.w.z-self.y.w*self.z.z*self.w.y-self.y.z*self.z.y*self.w.w-self.y.y*self.z.w*self.w.z)-
            self.x.y*(self.y.x*self.z.z*self.w.w+self.y.z*self.z.w*self.w.x+self.y.w*self.z.x*self.w.z-self.y.w*self.z.z*self.w.x-self.y.z*self.z.x*self.w.w-self.y.x*self.z.w*self.w.z)+
            self.x.z*(self.y.x*self.z.y*self.w.w+self.y.y*self.z.w*self.w.x+self.y.w*self.z.x*self.w.y-self.y.w*self.z.y*self.w.x-self.y.y*self.z.x*self.w.w-self.y.x*self.z.w*self.w.y)-
            self.x.w*(self.y.x*self.z.y*self.w.z+self.y.y*self.z.z*self.w.x+self.y.z*self.z.x*self.w.y-self.y.z*self.z.y*self.w.x-self.y.y*self.z.x*self.w.z-self.y.x*self.z.z*self.w.y)
        )
def posmatrix(pos: vector3):
    return matrix4(
        vector4(1, 0, 0, 0),
        vector4(0, 1, 0, 0),
        vector4(0, 0, 1, 0),
        vector4(pos.x, pos.y, pos.z, 1)
    )
def scalematrix(scale):
    if isinstance(scale, int) or isinstance(scale, float): scale=vector3(scale, scale, scale)
    return matrix4(
        vector4(scale.x, 0, 0, 0),
        vector4(0, scale.y, 0, 0),
        vector4(0, 0, scale.z, 0),
        vector4(0, 0, 0, 1)
    )
@dataclass(frozen=True)
class ray:
    origin: vector3
    direction: vector3
    def __post_init__(self):
        scale=math.sqrt(self.direction.x**2+self.direction.y**2+self.direction.z**2)
        object.__setattr__(self, "direction", vector3(self.direction.x/scale, self.direction.y/scale, self.direction.z/scale))
currentscene="testscene"
getobjects=importlib.import_module(f"scenes.{currentscene}.objects")
objects=getobjects.objects()
def transformray(rayt: ray, matrix: matrix4):
    origin4=vector4(
        rayt.origin.x,
        rayt.origin.y,
        rayt.origin.z,
        1
    )

    direction4=vector4(
        rayt.direction.x,
        rayt.direction.y,
        rayt.direction.z,
        0
    )

    localorigin4=matrix*origin4
    localdirection4=matrix*direction4

    localorigin=vector3(
        localorigin4.x,
        localorigin4.y,
        localorigin4.z
    )

    localdirection=vector3(
        localdirection4.x,
        localdirection4.y,
        localdirection4.z
    )

    return ray(
        localorigin,
        localdirection
    )
def makerapixelray(px, py):
    aspectratio=800/600.
    screenx=(px+0.5)/800
    screeny=(py+0.5)/600
    screenx=screenx*2-1
    screeny=1-screeny*2
    screenx*=aspectratio
    direction=vector3(
        screenx,
        screeny,
        1
    )
    return ray(
        vector3(0, 0, 0),
        direction
    )
def renderfromworldspace():
    surface=pygame.Surface(
        (WIDTH:=800, HEIGHT:=600)
    )
    for py in range(HEIGHT):
        for px in range(WIDTH):
            worldray=makerapixelray(px, py)
            closestdistance=None
            closestcolor=(0, 0, 0)
            for obj in objects:
                if obj.type=="complex":
                    localray=transformray(
                        worldray,
                        obj.inversematrix4
                    )
                    hit=obj.intersect(localray)
                    if hit is None:
                        continue
                    distance,color=hit
                    if (
                        closestdistance is None
                        or distance<closestdistance
                    ):
                        closestdistance=distance
                        closestcolor=color
            surface.set_at(
                (px, py),
                closestcolor
            )
    w.blit(surface, (0, 0))
with cProfile.Profile() as profile: renderfromworldspace()
pstats.Stats(profile).sort_stats(pstats.SortKey.TIME).print_stats(10)
pygame.display.flip()
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    pygame.display.flip()
    clock.tick(60)
pygame.quit()