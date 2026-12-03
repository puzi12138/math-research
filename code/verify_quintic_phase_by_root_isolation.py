"""Independent proof of the 171 strict large-strip inequalities.

The input is the separate Cayley-Hurwitz enumeration in this directory.
SymPy isolates all roots by rational intervals/rectangles. The inequality
calculations below use fractions and outward integer square roots.
"""

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
import json
from math import isqrt
from pathlib import Path

import sympy as sp


@dataclass(frozen=True)
class Interval:
    lo: F
    hi: F

    def __add__(self, other):
        other = enclose(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-enclose(other))

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        other = enclose(other)
        values = [x*y for x,y in product((self.lo,self.hi),(other.lo,other.hi))]
        return Interval(min(values), max(values))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = enclose(other)
        assert other.lo > 0
        return self * Interval(1/other.hi, 1/other.lo)

    def __pow__(self, n):
        assert n >= 0
        if n == 0:
            return enclose(1)
        if n % 2:
            return Interval(self.lo**n, self.hi**n)
        upper = max(abs(self.lo),abs(self.hi))**n
        lower = 0 if self.lo <= 0 <= self.hi else min(abs(self.lo),abs(self.hi))**n
        return Interval(F(lower),upper)

    def sqrt(self):
        assert self.lo >= 0
        scale = 2**60

        def rounded_down(x):
            return isqrt((x.numerator*scale*scale)//x.denominator)

        return Interval(F(rounded_down(self.lo),scale),F(rounded_down(self.hi)+1,scale))

    def at_least(self, value):
        return Interval(max(self.lo,value),max(self.hi,value))


def enclose(x):
    return x if isinstance(x, Interval) else Interval(F(x),F(x))


def cmul(z,w):
    x,y=z
    a,b=w
    return x*a-y*b,x*b+y*a


def as_fraction(r):
    return F(int(r.p),int(r.q))


def isolating_boxes(coefficients, precision):
    X=sp.symbols("X")
    p=sp.Poly.from_list(coefficients,gens=X)
    real,complex_roots=p.intervals(all=True,eps=sp.Rational(1,2**precision))
    assert sum(mult for _,mult in real+complex_roots)==5
    boxes=[]
    for (a,b),multiplicity in real:
        assert multiplicity==1
        boxes.append((Interval(as_fraction(a),as_fraction(b)),enclose(0)))
    for (a,b),multiplicity in complex_roots:
        assert multiplicity==1
        re1,im1 = a.as_real_imag()
        re2,im2 = b.as_real_imag()
        if im1>0:
            boxes.append((Interval(as_fraction(re1),as_fraction(re2)),
                          Interval(as_fraction(im1),as_fraction(im2))))
    return boxes


def margin(bounds,k,v):
    re,im=bounds
    x=re**2+im**2
    if x.lo<=1:
        return None
    radius=x.sqrt()
    if k==3:
        A,L=1+2*x,5*x**2+8*x-1
    else:
        A,L=2+2*x,6*x**2+16*x
    if v==0:
        lower=L-A*(re/x).at_least(0)-radius**k
    else:
        real,imag=enclose(1),enclose(0)
        for _ in range(v):
            real,imag=cmul((real,imag),(-re,-im))
        real=L+(A+v)*real
        imag=(A+v)*imag
        lower=(real**2+imag**2).sqrt()
    boundary=(2*(x-1)).at_least(1)
    energy=(F(7,8)*(211*x**3+38*x**2-107*x+542)).sqrt()
    return (radius**k*lower-boundary-energy).lo


def main():
    work=Path(__file__).resolve().parent
    source=json.loads((work/"unit-weight-quintic-candidates.json").read_text(encoding="utf-8"))
    assert len(source["candidates"])==19
    rows=[]
    minimum=100
    for index,candidate in enumerate(source["candidates"],1):
        coefficients=candidate["coefficients_descending"]
        for precision in (12,17,22,28):
            boxes=isolating_boxes(coefficients,precision)
            tests=[]
            for k in (3,4):
                for v in range(k+1):
                    choices=[]
                    for n,box in enumerate(boxes):
                        m=margin(box,k,v)
                        if m is not None and m>0:
                            choices.append((m,n))
                    if choices:
                        m,n=max(choices)
                        m_floor=(m.numerator*10**6)//m.denominator
                        tests.append({"width":k,"preceding_width":v,
                                      "root_box_index":n,"margin_floor_millionths":m_floor})
            if len(tests)==9:
                break
        assert len(tests)==9,(index,coefficients,tests)
        minimum=min(minimum,min(t["margin_floor_millionths"] for t in tests)/10**6)
        rows.append({"index":index,"coefficients_descending":coefficients,
                     "precision_bits":precision,
                     "root_boxes":[[str(v) for i in box for v in (i.lo,i.hi)]
                                   for box in boxes],"tests":tests})
        print(index,precision,min(t["margin_floor_millionths"] for t in tests),flush=True)
    result={"symbolic_library":sp.__version__,"semantics":"v=0 denotes entry depth >=3",
            "unit":"certified gap at least the integer divided by 10^6",
            "root_box_coordinate_order":["re_lo","re_hi","im_lo","im_hi"],
            "total_tests":sum(len(r["tests"]) for r in rows),"results":rows}
    (work/"unit-weight-quintic-phase-independent.json").write_text(
        json.dumps(result,indent=2)+"\n",encoding="utf-8",newline="\n")
    print("Strict inequalities",result["total_tests"],"smallest margin floor",minimum)


if __name__=="__main__":
    main()
