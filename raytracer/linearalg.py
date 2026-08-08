import math
from dataclasses import dataclass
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
    def magnitude(self):
        return math.sqrt(self.x**2+self.y**2)
    def normalize(self):
        scale=math.sqrt(self.x**2+self.y**2)
        return vector2(self.x/scale, self.y/scale)
    def __repr__(self):
        return f"vector2({self.x}, {self.y})"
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
    def magnitude(self):
        return math.sqrt(self.x**2+self.y**2+self.z**2)
    def normalize(self):
        scale=math.sqrt(self.x**2+self.y**2+self.z**2)
        return vector3(self.x/scale, self.y/scale, self.z/scale)
    def __repr__(self):
        return f"vector3({self.x}, {self.y}, {self.z})"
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
    def magnitude(self):
        return math.sqrt(self.x**2+self.y**2+self.z**2+self.w**2)
    def __repr__(self):
        return f"vector4({self.x}, {self.y}, {self.z}, {self.w})"
@dataclass(frozen=True)
class matrix2: # x   y
    x: vector2 #x.x y.x
    y: vector2 #x.y y.y
    def __mul__(self, other):
        if isinstance(other, vector2):
            return vector2(
                self.x.x*other.x+self.y.x*other.y,
                self.x.y*other.x+self.y.y*other.y
            )
        if isinstance(other, matrix2):
            return matrix2(
                self*other.x,
                self*other.y
            )
        return NotImplemented
    def determinant(self): return self.x.x*self.y.y-self.x.y*self.y.x
    def inverse(self):
        det=self.determinant()
        if det==0: raise ValueError("Matrix is not invertible")
        return matrix2(
            vector2(self.y.y/det, -self.x.y/det),
            vector2(-self.y.x/det, self.x.x/det)
        )
    def __repr__(self):
        return f"matrix2({self.x}, {self.y})"
@dataclass(frozen=True)
class matrix3: # x   y   z
    x: vector3 #x.x y.x z.x
    y: vector3 #x.y y.y z.y
    z: vector3 #x.z y.z z.z
    def __mul__(self, other):
        if isinstance(other, vector3):
            return vector3(
                self.x.x*other.x+self.y.x*other.y+self.z.x*other.z,
                self.x.y*other.x+self.y.y*other.y+self.z.y*other.z,
                self.x.z*other.x+self.y.z*other.y+self.z.z*other.z
            )
        if isinstance(other, matrix3):
            return matrix3(
                self*other.x,
                self*other.y,
                self*other.z
            )
        return NotImplemented
    def determinant(self):
        return (
            self.x.x*(self.y.y*self.z.z-self.y.z*self.z.y)-
            self.x.y*(self.y.x*self.z.z-self.y.z*self.z.x)+
            self.x.z*(self.y.x*self.z.y-self.y.y*self.z.x)
        )
    def inverse(self):
        det=self.determinant()
        if det==0: raise ValueError("Matrix is not invertible")
        return matrix3(
            vector3((self.y.y*self.z.z-self.y.z*self.z.y)/det, (self.x.z*self.z.y-self.x.y*self.z.z)/det, (self.x.y*self.y.z-self.x.z*self.y.y)/det),
            vector3((self.y.z*self.z.x-self.y.x*self.z.z)/det, (self.x.x*self.z.z-self.x.z*self.z.x)/det, (self.x.z*self.y.x-self.x.x*self.y.z)/det),
            vector3((self.y.x*self.z.y-self.y.y*self.z.x)/det, (self.x.y*self.z.x-self.x.x*self.z.y)/det, (self.x.x*self.y.y-self.x.y*self.y.x)/det)
        )
    def __repr__(self):
        return f"matrix3({self.x}, {self.y}, {self.z})"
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
        if isinstance(other, ray):
            origin4=vector4(other.origin.x, other.origin.y, other.origin.z, 1)
            direction4=vector4(other.direction.x, other.direction.y, other.direction.z, 0)
            localorigin4=self*origin4
            localdirection4=self*direction4
            localorigin=vector3(localorigin4.x, localorigin4.y, localorigin4.z)
            localdirection=vector3(localdirection4.x, localdirection4.y, localdirection4.z)
            return ray(localorigin, localdirection)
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
    def inverse(self):
        det=self.determinant()
        if det==0:
            raise ValueError("Matrix is not invertible")
        m=[
            [self.x.x, self.y.x, self.z.x, self.w.x],
            [self.x.y, self.y.y, self.z.y, self.w.y],
            [self.x.z, self.y.z, self.z.z, self.w.z],
            [self.x.w, self.y.w, self.z.w, self.w.w],
        ]
        def minor(row, col):
            return [[m[r][c] for c in range(4) if c!=col] for r in range(4) if r!=row]
        def det3(a):
            return (
                    a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
                    -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
                    +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])
            )
        cof=[[((-1)**(r+c))*det3(minor(r, c)) for c in range(4)] for r in range(4)]
        inv=[[cof[c][r]/det for c in range(4)] for r in range(4)]
        return matrix4(
            vector4(inv[0][0], inv[1][0], inv[2][0], inv[3][0]),
            vector4(inv[0][1], inv[1][1], inv[2][1], inv[3][1]),
            vector4(inv[0][2], inv[1][2], inv[2][2], inv[3][2]),
            vector4(inv[0][3], inv[1][3], inv[2][3], inv[3][3]),
        )
    def __repr__(self):
        return f"matrix4({self.x}, {self.y}, {self.z}, {self.w})"
@dataclass(frozen=True)
class ray:
    origin: vector3
    direction: vector3
    def __post_init__(self):
        scale=math.sqrt(self.direction.x**2+self.direction.y**2+self.direction.z**2)
        object.__setattr__(self, "direction", vector3(self.direction.x/scale, self.direction.y/scale, self.direction.z/scale))
def transformray(rayt: ray, matrix: matrix4):
    origin4=vector4(rayt.origin.x, rayt.origin.y, rayt.origin.z, 1)
    direction4=vector4(rayt.direction.x, rayt.direction.y, rayt.direction.z, 0)
    localorigin4=matrix*origin4
    localdirection4=matrix*direction4
    localorigin=vector3(localorigin4.x, localorigin4.y, localorigin4.z)
    localdirection=vector3(localdirection4.x, localdirection4.y, localdirection4.z)
    return ray(localorigin, localdirection)
def posmatrix(*pos):
    if len(pos)==1 and isinstance(pos[0], vector3):
        return matrix4(
            vector4(1, 0, 0, 0),
            vector4(0, 1, 0, 0),
            vector4(0, 0, 1, 0),
            vector4(pos[0].x, pos[0].y, pos[0].z, 1)
        )
    if len(pos)==3:
        return matrix4(
            vector4(1, 0, 0, 0),
            vector4(0, 1, 0, 0),
            vector4(0, 0, 1, 0),
            vector4(pos[0], pos[1], pos[2], 1)
        )
def scalematrix(*scale):
    if len(scale)==1:
        scale=scale[0]
        if isinstance(scale, int) or isinstance(scale, float): scale=vector3(scale, scale, scale)
        return matrix4(
            vector4(scale.x, 0, 0, 0),
            vector4(0, scale.y, 0, 0),
            vector4(0, 0, scale.z, 0),
            vector4(0, 0, 0, 1)
        )
    return matrix4(
        vector4(scale[0], 0, 0, 0),
        vector4(0, scale[1], 0, 0),
        vector4(0, 0, scale[2], 0),
        vector4(0, 0, 0, 1)
    )
def eulerrotatematrix(roll, pitch, yaw):
    cr=math.cos(roll)
    sr=math.sin(roll)
    cp=math.cos(pitch)
    sp=math.sin(pitch)
    cy=math.cos(yaw)
    sy=math.sin(yaw)
    return matrix4(
        vector4(cp*cy, sr*sp*cy-cr*sy, cr*sp*cy+sr*sy, 0),
        vector4(cp*sy, sr*sp*sy+cr*cy, cr*sp*sy-sr*cy, 0),
        vector4(-sp, sr*cp, cr*cp, 0),
        vector4(0, 0, 0, 1)
    )
def vector3to4(vec: vector3, w=0): return vector4(vec.x, vec.y, vec.z, w)
def vector4to3(vec: vector4): return vector3(vec.x, vec.y, vec.z)
def vector2to3(vec: vector2, z=0): return vector3(vec.x, vec.y, z)
def vector3to2(vec: vector3): return vector2(vec.x, vec.y)
def matrix3to4(mat: matrix3): return matrix4(
    vector4(mat.x.x, mat.x.y, mat.x.z, 0),
    vector4(mat.y.x, mat.y.y, mat.y.z, 0),
    vector4(mat.z.x, mat.z.y, mat.z.z, 0),
    vector4(0, 0, 0, 1)
)
def matrix4to3(mat: matrix4): return matrix3(
    vector3(mat.x.x, mat.x.y, mat.x.z),
    vector3(mat.y.x, mat.y.y, mat.y.z),
    vector3(mat.z.x, mat.z.y, mat.z.z)
)
def matrix2to3(mat: matrix2): return matrix3(
    vector3(mat.x.x, mat.x.y, 0),
    vector3(mat.y.x, mat.y.y, 0),
    vector3(0, 0, 1)
)
def matrix3to2(mat: matrix3): return matrix2(
    vector2(mat.x.x, mat.x.y),
    vector2(mat.y.x, mat.y.y)
)