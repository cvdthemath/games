#float limit: 1.79e308
#arbitrary precision integers limit: 1e1000
#bignum limit: F1e1000
#bbignum limit: 10{1e1000+1}1e10





import math, time
maxlog=1024*math.log10(2)-1e-13
maxlayer=int(1e10)
lim=10.0**maxlog
floatinf=float("inf")
class bignum:
    def __init__(self, *args):
        if len(args)==1:
            try:
                self.layer=0
                self.value=float(abs(args[0]))
                self.sign=1 if args[0]>=0 else -1
            except Exception:
                if isinstance(args[0], int):
                    self.layer=1
                    self.value=float(math.log10(args[0]))
                    self.sign=1 if args[0]>=0 else -1
        elif len(args)==2:
            self.sign=1
            self.layer=int(args[0])
            self.value=float(args[1])
        elif len(args)==3:
            self.sign=1 if args[0]>=0 else -1
            self.layer=int(args[1])
            self.value=float(args[2])
        while self.layer>0 and self.value<maxlog:
            self.value=10.0**self.value
            self.layer-=1
    def __neg__(self):
        return bignum(-self.sign, self.layer, self.value)
    def __eq__(self, other):
        return self.sign==other.sign and self.layer==other.layer and self.value==other.value
    def __lt__(self, other):
        if self.sign!=other.sign:
            return self.sign<other.sign
        if self.layer!=other.layer:
            return self.layer<other.layer if self.sign==1 else self.layer>other.layer
        return self.value<other.value if self.sign==1 else self.value>other.value
    def __gt__(self, other):
        return not (self<other or self==other)
    def __le__(self, other):
        return self<other or self==other
    def __ge__(self, other):
        return self>other or self==other
    def __copy__(self):
        return bignum(self.sign, self.layer, self.value)
    def __add__(self, other):
        if self.sign==-1:
            if other.sign==-1: return -(-self+-other)
            return other-(-self)
        if other.sign==-1: return self-(-other)
        if self<other: return other+self
        if other.layer==0 and other.value==0: return self.__copy__()
        if self.layer>=2: return self.__copy__()
        if other.layer==0:
            if self.layer==0:
                m=self.value+other.value
                if m<float("inf"): return bignum(1, 0, m)
                return bignum(1, 1, math.log10(self.value)+math.log10(1+10**(math.log10(other.value)-math.log10(self.value))))
            return bignum(1, 1, self.value+math.log10(1+10**(math.log10(other.value)-self.value)))
        return bignum(1, 1, self.value+math.log10(1+10**(other.value-self.value)))
    def __sub__(self, other):
        if self.sign==-1:
            if other.sign==-1: return -(-self--other)
            return -(-self+other)
        if other.sign==-1: return self+-other
        if self<other: return -(other-self)
        if self==other: return bignum(1, 0, 0.0)
        if other.layer==0 and other.value==0: return self.__copy__()
        if self.layer>=2: return self.__copy__()
        if other.layer==0:
            if self.layer==0: return bignum(1, 0, self.value-other.value)
            inner=1-10**(math.log10(other.value)-self.value)
            if inner<=0: inner=1e-300
            return bignum(1, 1, self.value+math.log10(inner))
        inner=1-10**(other.value-self.value)
        if inner<=0: inner=1e-300
        return bignum(1, 1, self.value+math.log10(inner))
    def __mul__(self, other):
        if (self.layer==0 and self.value==0) or (other.layer==0 and other.value==0): return bignum(1, 0, 0.0)
        if self.sign==-1:
            if other.sign==-1: return -self*-other
            return -(-self*other)
        if other.sign==-1: return -self*-other
        if self.layer<other.layer: return other*self
        if other.layer==0:
            if self.layer==0:
                m=self.value*other.value
                if m<float("inf"): return bignum(1, 0, m)
                return bignum(1, 1, math.log10(self.value)+math.log10(other.value))
            if self.layer==1: return bignum(1, 1, self.value+math.log10(other.value))
            return self.__copy__()
        a=bignum(1, self.layer-1, self.value)+bignum(1, other.layer-1, other.value)
        return bignum(a.sign, a.layer+1, a.value)
    def __truediv__(self, other):
        if other.value==0: raise ZeroDivisionError
        if self.sign==-1:
            if other.sign==-1: return -self/-other
            return -(-self/other)
        if other.sign==-1: return -self/-other
        if self.layer<other.layer:
            if self.layer>=1: return bignum(1, 0, 0.0)
            if other.layer>=2: return bignum(1, 0, 0.0)
            val=self.value
            if val==0: return bignum(1, 0, 0.0)
            return bignum(1, self.sign*other.sign, -other.value+math.log10(val))
        if other.layer==0:
            if self.layer==0:
                m=self.value/other.value
                if m<float("inf"): return bignum(1, 0, m)
                return bignum(1, 1, math.log10(self.value)-math.log10(other.value))
            if self.layer==1: return bignum(1, 1, self.value-math.log10(other.value))
            return self.__copy__()
        a=bignum(self.sign, self.layer-1, self.value)-bignum(other.sign, other.layer-1, other.value)
        if a.sign==1: return bignum(1, a.layer+1, a.value)
        if a.layer>=1: return bignum(1, 0, 0.0)
        return bignum(1, 1, -a.value)
    def __pow__(self, power, modulo=None):
        if self.sign==-1: raise ValueError
        if power.sign==-1: return bignum(1)/(self**-power)
        return (self.log10()*power).exp10()
    def root(self, root):
        if self.sign==-1: raise ValueError
        if root.sign==-1: raise ValueError
        return (self.log10()/root).exp10()
    def intpow(self, power):
        if self.sign==-1:
            if power<0: return bignum(1)/((-self).intpow(-power))*(bignum(1) if power%2==0 else bignum(-1))
            return (-self).intpow(power)*(bignum(1) if power%2==0 else bignum(-1))
        if power<0: return bignum(1)/self.intpow(-power)
        return (self.log10()*bignum(power)).exp10()
    def introot(self, root):
        if root<=0: raise ValueError
        if self.sign==-1: return (-self).introot(root)*(bignum(1) if root%2==0 else bignum(-1))
        return (self.log10()/bignum(root)).exp10()
    def __repr__(self, explimit=7, superexplimit=14, rounding=2, introunding=0):
        sgn="-" if self.sign==-1 else ""
        if self.layer==0:
            if self.value<10**explimit: return f"{self.sign*self.value:.{introunding}f}" if introunding else str(int(self.sign*self.value))
            l=math.log10(self.value)
            return f"{sgn}{10**(l-math.floor(l)):.{rounding}f}e{math.floor(l)}"
        if self.layer==1:
            if self.value<10**superexplimit: return f"{sgn}{10**(self.value-math.floor(self.value)):.{rounding}f}e{math.floor(self.value)}"
            return f"{sgn}ee{math.log10(self.value):.{rounding}f}"
        if self.layer<5:
            if self.value<10**superexplimit: return f"{sgn}{"e"*self.layer}{self.value:.{rounding}f}"
            return f"{sgn}{"e"*(self.layer+1)}{math.log10(self.value):.{rounding}f}"
        if self.layer<10**explimit:
            vv=self.value
            ll=self.layer
            while vv>=10:
                vv=math.log10(vv)
                ll+=1
            return f"{sgn}{vv:.{rounding}f}F{ll}"
        ff=float(str(self.layer)[:explimit-1])*10.0**(-explimit+2)
        return f"{sgn}F{ff:.{rounding}f}e{len(str(self.layer))-1}"
    def __str__(self): return self.__repr__()
    def exp10(self):
        if self.sign==1: return bignum(1, self.layer+1, self.value)
        if self.layer==0: return bignum(1, 1, -self.value)
        return bignum(1, 0, 0.0)
    def log10(self):
        if self.sign==-1: raise ValueError
        if self.layer==0: return bignum(1, 0, math.log10(self.value))
        return bignum(1, self.layer-1, self.value)
    def floor(self):
        if self.layer==0: return bignum(1, 0, math.floor(self.value)) if self.sign==1 else bignum(-1, 0, math.ceil(self.value))
        return self.__copy__()
    def ceil(self):
        if self.layer==0: return bignum(1, 0, math.ceil(self.value)) if self.sign==1 else bignum(-1, 0, math.floor(self.value))
        return self.__copy__()
zero=bignum(0)
one=bignum(1)
ten=bignum(10)
inf=bignum(1, maxlog)
superinf=bignum(308, 1.7976)
def _F(h, x):
    if h==0:
        try:
            return 10.0**x
        except OverflowError:
            return floatinf
    if x<=0:
        return x+1.0
    if x<1:
        return 10.0**x
    if x>=3 or (h>=2 and x>=2):
        return floatinf
    return _F(h-1, _F(h, x-1.0))
def _c(x):
    return x if isinstance(x, bbignum) else bbignum(x)
def _fmt_int(n, rounding=2):
    if n<10**7:
        return str(n)
    s=str(n)
    return f"{float(s[:rounding+2])/10**(rounding+1):.{rounding}f}e{len(s)-1}"
class bbignum:
    def __init__(self, *args):
        h=0
        if len(args)==1:
            x=args[0]
            if isinstance(x, bbignum): s, L, v, h=x.sign, x.layer, x.value, x.hyperop
            elif isinstance(x, bignum): s, L, v, h=x.sign, x.layer, x.value, 0
            else:
                try:
                    L=0
                    v=float(abs(x))
                    s=1 if x>=0 else -1
                except OverflowError:
                    if isinstance(x, int):
                        L=1
                        v=math.log10(abs(x))
                        s=1 if x>=0 else -1
                    else:
                        raise
        elif len(args)==2:
            s, L, v=1, int(args[0]), float(args[1])
        elif len(args)==3:
            s=1 if args[0]>=0 else -1
            L, v=int(args[1]), float(args[2])
        elif len(args)==4:
            s=1 if args[0]>=0 else -1
            L, v, h=int(args[1]), float(args[2]), int(args[3])
        else:
            raise TypeError("bbignum takes 1 to 4 arguments")
        self.sign, self.layer, self.value, self.hyperop=self._normalize(s, L, v, h)
    @staticmethod
    def _normalize(s, L, v, h):
        if L<0:
            L=0
        if h<0:
            h=0
        while True:
            if L==0:
                h=0
                break
            if h==0:
                while L>0 and v<maxlog:
                    v=10.0**v
                    L-=1
            else:
                while L>0:
                    y=_F(h, v)
                    if y<lim:
                        v=y
                        L-=1
                    else:
                        break
            if L==0:
                h=0
                break
            if h>=1 and L==1 and v<maxlayer+1:
                k=int(math.floor(v))
                f=v-k
                L, v, h=k, 10.0**f, h-1
                continue
            if L>maxlayer:
                v, L, h=float(L), 1, h+1
                continue
            break
        if L==0:
            if v<0:
                v, s=-v, -s
            if v==0:
                s=1
        return s, L, v, h
    def iszero(self):
        return self.layer==0 and self.value==0
    def __neg__(self):
        return bbignum(-self.sign, self.layer, self.value, self.hyperop)
    def __abs__(self):
        return bbignum(1, self.layer, self.value, self.hyperop)
    def __copy__(self):
        return bbignum(self.sign, self.layer, self.value, self.hyperop)
    def __float__(self):
        if self.hyperop>0 or self.layer>1:
            return self.sign*floatinf
        if self.layer==0:
            return self.sign*self.value
        return self.sign*_F(0, self.value)
    def __hash__(self):
        return hash((self.sign, self.layer, self.value, self.hyperop))
    def __eq__(self, other):
        other=_c(other)
        return (self.sign==other.sign and self.layer==other.layer
                and self.value==other.value and self.hyperop==other.hyperop)
    def __lt__(self, other):
        other=_c(other)
        if self.sign!=other.sign:
            return self.sign<other.sign
        pos=self.sign==1
        if self.hyperop!=other.hyperop:
            return self.hyperop<other.hyperop if pos else self.hyperop>other.hyperop
        if self.layer!=other.layer:
            return self.layer<other.layer if pos else self.layer>other.layer
        return self.value<other.value if pos else self.value>other.value
    def __gt__(self, other):
        other=_c(other)
        return not (self<other or self==other)
    def __le__(self, other):
        other=_c(other)
        return self<other or self==other
    def __ge__(self, other):
        other=_c(other)
        return self>other or self==other
    def __add__(self, other):
        other=_c(other)
        if self.sign==-1:
            if other.sign==-1:
                return -(-self+-other)
            return other-(-self)
        if other.sign==-1:
            return self-(-other)
        if self<other:
            return other+self
        if other.iszero():
            return self.__copy__()
        if self.layer>=2 or self.hyperop>0:
            return self.__copy__()
        if other.layer==0:
            if self.layer==0:
                m=self.value+other.value
                if m<floatinf:
                    return bbignum(1, 0, m)
                return bbignum(1, 1, math.log10(self.value)
                               +math.log10(1+10**(math.log10(other.value)-math.log10(self.value))))
            return bbignum(1, 1, self.value+math.log10(1+10**(math.log10(other.value)-self.value)))
        return bbignum(1, 1, self.value+math.log10(1+10**(other.value-self.value)))
    def __sub__(self, other):
        other=_c(other)
        if self.sign==-1:
            if other.sign==-1:
                return -(-self--other)
            return -(-self+other)
        if other.sign==-1:
            return self+-other
        if self<other:
            return -(other-self)
        if self==other:
            return bbignum(1, 0, 0.0)
        if other.iszero():
            return self.__copy__()
        if self.layer>=2 or self.hyperop>0:
            return self.__copy__()
        if other.layer==0:
            if self.layer==0:
                return bbignum(1, 0, self.value-other.value)
            inner=1-10**(math.log10(other.value)-self.value)
            if inner<=0:
                inner=1e-300
            return bbignum(1, 1, self.value+math.log10(inner))
        inner=1-10**(other.value-self.value)
        if inner<=0:
            inner=1e-300
        return bbignum(1, 1, self.value+math.log10(inner))
    def __mul__(self, other):
        other=_c(other)
        if self.iszero() or other.iszero():
            return bbignum(1, 0, 0.0)
        if self.sign==-1:
            if other.sign==-1:
                return -self*-other
            return -(-self*other)
        if other.sign==-1:
            return -(self*-other)
        if (self.hyperop, self.layer)<(other.hyperop, other.layer):
            return other*self
        if self.hyperop>0:
            return self.__copy__() if self>=other else other.__copy__()
        if other.layer==0:
            if self.layer==0:
                m=self.value*other.value
                if m<floatinf:
                    return bbignum(1, 0, m)
                return bbignum(1, 1, math.log10(self.value)+math.log10(other.value))
            if self.layer==1:
                return bbignum(1, 1, self.value+math.log10(other.value))
            return self.__copy__()
        a=bbignum(1, self.layer-1, self.value)+bbignum(1, other.layer-1, other.value)
        return a.exp10()
    def __truediv__(self, other):
        other=_c(other)
        if other.iszero(): raise ZeroDivisionError
        if self.iszero():
            return bbignum(1, 0, 0.0)
        if self.sign==-1:
            if other.sign==-1:
                return -self/-other
            return -(-self/other)
        if other.sign==-1:
            return -(self/-other)
        if self.hyperop>0 or other.hyperop>0:
            if self==other:
                return bbignum(1)
            if self<other:
                return bbignum(1, 0, 0.0)
            return self.__copy__()
        if self.layer<other.layer:
            if self.layer>=1 or other.layer>=2:
                return bbignum(1, 0, 0.0)
            return bbignum(1, 1, -other.value+math.log10(self.value))
        if other.layer==0:
            if self.layer==0:
                m=self.value/other.value
                if m<floatinf:
                    return bbignum(1, 0, m)
                return bbignum(1, 1, math.log10(self.value)-math.log10(other.value))
            if self.layer==1:
                return bbignum(1, 1, self.value-math.log10(other.value))
            return self.__copy__()
        a=bbignum(1, self.layer-1, self.value)-bbignum(1, other.layer-1, other.value)
        if a.sign==1:
            return a.exp10()
        if a.layer>=1:
            return bbignum(1, 0, 0.0)
        return bbignum(1, 1, -a.value)
    def __pow__(self, power, modulo=None):
        power=_c(power)
        if self.sign==-1:
            raise ValueError
        if self.iszero():
            return bbignum(1) if power.iszero() else bbignum(1, 0, 0.0)
        if power.sign==-1:
            return bbignum(1)/(self**-power)
        return (self.log10()*power).exp10()
    def root(self, root):
        root=_c(root)
        if self.sign==-1:
            raise ValueError
        if root.sign==-1:
            raise ValueError
        return (self.log10()/root).exp10()
    def intpow(self, power):
        if self.sign==-1:
            if power<0:
                return bbignum(1)/((-self).intpow(-power))*(bbignum(1) if power%2==0 else bbignum(-1))
            return (-self).intpow(power)*(bbignum(1) if power%2==0 else bbignum(-1))
        if power<0:
            return bbignum(1)/self.intpow(-power)
        return (self.log10()*bbignum(power)).exp10()
    def introot(self, root):
        if root<=0:
            raise ValueError
        if self.sign==-1:
            return (-self).introot(root)*(bbignum(1) if root%2==0 else bbignum(-1))
        return (self.log10()/bbignum(root)).exp10()
    def exp10(self):
        if self.sign==1:
            if self.hyperop>0:
                return self.__copy__()
            return bbignum(1, self.layer+1, self.value)
        if self.layer==0:
            return bbignum(1, 1, -self.value)
        return bbignum(1, 0, 0.0)
    def log10(self):
        if self.sign==-1:
            raise ValueError
        if self.hyperop>0:
            return self.__copy__()
        if self.layer==0:
            return bbignum(1, 0, math.log10(self.value))
        return bbignum(1, self.layer-1, self.value)
    def floor(self):
        if self.layer==0:
            return bbignum(1, 0, math.floor(self.value)) if self.sign==1 else bbignum(-1, 0, math.ceil(self.value))
        return self.__copy__()
    def ceil(self):
        if self.layer==0:
            return bbignum(1, 0, math.ceil(self.value)) if self.sign==1 else bbignum(-1, 0, math.floor(self.value))
        return self.__copy__()
    def hyper(self, n, other):
        """self {n} other n=0: self^other, n=1: self^^other, n=2: self^^^other, ..."""
        n=int(n)
        if n<0:
            raise ValueError
        b=_c(other)
        if n==0:
            return self**b
        a=self
        if a.sign==-1 or a.iszero():
            raise ValueError
        if a==bbone:
            return bbignum(1)
        if b.sign==-1 or b.iszero():
            return b+bbone
        if b<bbone:
            return a**b
        if b.layer==0 and b.value<=100:
            k=int(b.value)
            f=b.value-k
            r=a**bbignum(f) if f>0 else bbignum(1)
            for i in range(k):
                r=a.hyper(n-1, r)
            return r
        k0, t=1, a
        while t<bbten and k0<1000:
            k0+=1
            t=a.hyper(n, bbignum(k0))
        if t<bbten:
            return a.hyper(n, bbignum(100))
        return tenhyper(n, b-bbignum(k0-1))
    def __repr__(self, explimit=7, superexplimit=14, rounding=2, introunding=0):
        sgn="-" if self.sign==-1 else ""
        L, v, h=self.layer, self.value, self.hyperop
        def op(k):
            if k==0:
                return "e"
            if k<=21:
                return chr(69+k)
            return f"10{{{k}}}"
        if L==0:
            if v<10**explimit:
                return f"{self.sign*v:.{introunding}f}" if introunding else str(int(self.sign*v))
            L, v=1, math.log10(v)
        while v>=(10.0 if L>=5 else 10.0**superexplimit):
            v=float(invf(h, bbignum(v)))
            L+=1
        if L>=5:
            if L>=10**(explimit if self<bbignum(1e7) else superexplimit): return f"{sgn}{op(h+1)}{_fmt_int(L, rounding)}"
            if h+1<=21: return f"{sgn}{v:.{rounding}f}{op(h+1)}{L}"
            return f"{sgn}{op(h+1)}{L+math.log10(v):.{rounding}f}"
        groups=[[h, L]]
        while groups:
            gh, c=groups[-1]
            if gh>0 and v<superexplimit:
                groups[-1][1]-=1
                if groups[-1][1]==0:
                    groups.pop()
                k=int(v)
                if k>0: groups.append([gh-1, k])
                v=10.0**(v-k)
            elif gh==0 and ((c>1 and v<superexplimit) or (c==1 and v<explimit)):
                groups[-1][1]-=1
                v=10.0**v
            else: break
        tail=f"{v:.{rounding}f}"
        if groups and groups[-1][1]==1 and groups[-1][0]<=21:
            gh=groups.pop()[0]
            y=int(v)
            x=10.0**(v-y)
            if round(x, rounding)>=10:
                x, y=1.0, y+1
            tail=f"{x:.{rounding}f}{op(gh)}{y}"
        if len(groups)==0: return tail
        if groups[-1][1]>1 or groups[-1][0]>21: return sgn+"".join(op(g)*c for g, c in groups)+tail
        return sgn+"".join(op(g)*c for g, c in groups[:-1])+f"{10.0**(v-int(v)):.{rounding}f}{op(groups[-1][0])}{int(v)}"
    def __str__(self): return self.__repr__()
bbzero=bbignum(0)
bbone=bbignum(1)
bbten=bbignum(10)
def invf(h, b):
    if h==0:
        return b.log10()
    if b<=bbone:
        return b-bbone
    if b<bbten:
        return b.log10()
    if b.hyperop>h:
        return b.__copy__()
    if b.hyperop==h:
        return bbignum(1, b.layer-1, b.value, h)
    k=0
    while b>=bbten and k<100000:
        if b.hyperop==h-1 and b.layer>=1:
            k+=b.layer
            b=bbignum(1, 0, b.value)
            continue
        b=invf(h-1, b)
        k+=1
    base=b-bbone if b<=bbone else b.log10()
    return bbignum(float(k))+base
def tenhyper(n, b):
    if b.sign==-1 or b.iszero():
        return b+bbone
    if b<bbone:
        return b.exp10()
    if b.hyperop>n:
        return b.__copy__()
    m, x=1, b
    for i in range(1000):
        if x.layer==0:
            return bbignum(1, m, x.value, n)
        if x.hyperop==n:
            m+=x.layer
            x=bbignum(1, 0, x.value)
            continue
        if x.hyperop>n:
            return x
        x=invf(n, x)
        m+=1
    return x
