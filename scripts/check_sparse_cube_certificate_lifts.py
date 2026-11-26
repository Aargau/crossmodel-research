"""Verify the generic moment, divided-difference and norm identities in the circuit builder."""
from sympy import QQ, ZZ
from sympy.polys.rings import ring

from build_sparse_cube_original_certificate import differences, geom, raw_cube_moments
from check_sparse_cube_original_certificate import cube_moments


def check():
    # Independent fourth-order recurrence on the four frequencies of a cube.
    moments = raw_cube_moments()
    # The independent recurrence uses cube mean 3x. QQ(1,3) in that routine
    # needs a rational coefficient ring even though the output is integral.
    rational, rx, rv, rs = ring("x,v,s", QQ)
    independent = cube_moments(3*rx, rv, rs)
    if any(rational.from_dict(f) != h for f,h in zip(moments,independent)):
        raise ValueError("The two raw-cube recurrences disagree")

    _, x, base_v, base_s, k, delta, eta, w, z = ring("x,v,s,k,delta,eta,w,z", ZZ)
    # The formal z denotes d+b+K. This treats z and K as arbitrary. The same
    # identity therefore holds after evaluating at any of the three mean nodes.
    v, s = base_v+delta*k, base_s+eta
    flat = base_s-w*z
    def evaluate(poly, v, s):
        return sum(int(a)*x**i*v**j*s**k for (i,j,k),a in poly.items())
    for n, f in enumerate(moments):
        dv, ds, sw = differences(f, x, v, base_v, s, base_s, flat)
        g = evaluate(f, base_v, base_s)
        if evaluate(f, v, s) - g != delta*k*dv + eta*ds:
            raise ValueError(f"Off-chart correction failed at order {n}")
        if g - evaluate(f, base_v, flat) != w*z*sw:
            raise ValueError(f"Curvature difference failed at order {n}")

    _, v1, v2, v3, k1, k2, k3, delta = ring("v1,v2,v3,k1,k2,k3,t", ZZ)
    vs = (v1,v2,v3)
    projected = tuple(v-delta*k for v,k in zip(vs,(k1,k2,k3)))
    a,b,c = projected
    if v1*v2*v3-a*b*c != delta*(k1*b*c + v1*k2*c + v1*v2*k3):
        raise ValueError("Variance norm correction failed")

    r, h, w, b = ring("h,w,b", ZZ)
    for n in (7,8,229):
        if n == 229:
            if (h-1)*geom(h,r.one,n) != h**n-1:
                raise ValueError("Saturation correction failed")
        elif (h-w*b)*geom(h,w*b,n) != h**n-(w*b)**n:
            raise ValueError("Chart gluing failed")
    print("The two raw-cube recurrences agree symbolically through order nine.")
    print("Both divided differences hold at all ten orders over the integer polynomial ring.")
    print("The norm correction and the gluing and saturation identities hold symbolically.")


if __name__ == "__main__":
    check()
