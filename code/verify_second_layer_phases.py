"""Check the displayed polynomial identities exactly. Requires Python and SymPy."""

import sympy as sp


def verify():
    s, m, X, y = sp.symbols("s m X y")
    D = 1 + s
    M = 1 - 2*s + 3*s**2

    def p(n):
        return sum((-s)**i for i in range(n+1))

    def H(n):
        return sum((i+1)*(-s)**i for i in range(n+1))

    def equal(lhs, rhs):
        difference = sp.cancel(lhs - rhs)
        if difference != 0:
            raise ValueError(f"Nonzero symbolic difference: {difference}")

    # m is formal here. Substitute the three finite-sum formulas for even m.
    pm = (1+X)/D
    t = (1+s**2*X)/(D*M)
    h = (1-(m+3)*s*X-(m+2)*s**2*X)/D**2

    def J(z):
        return (1-s*X)/D - z*h - (3*s-1)*z**2

    equal(D**3*J(pm), 1-2*s**2
          + ((m-4)*(s**2+s)+(1-s)*(s**2+3*s+1))*X
          + ((m-1)*s**2+(m+1)*s+1)*X**2)
    Y = 3*s-2
    e0 = (Y**6+14*Y**5+75*Y**4+212*Y**3+325*Y**2+174*Y+9)/81
    e1 = ((m-4)*(3*s**4+s**3-s**2+s)
          + s*(1-s)*(9*s**5+15*s**4+10*s**3+5*s**2+s+6))
    e2 = s**3*(m*(3*s**3+s**2-s+1)+3*(s**3+s**2-s+1))
    equal(D**3*M**2*J(t), e0+e1*X+e2*X**2)
    print("Both even-phase identities hold as polynomial identities in m, s, X.")

    def residual(phase, index):
        T = p(phase+2)
        return M**2*p(index) - T*M*H(phase+1) - (3*s-1)*T**2

    z = 2*s-1
    equal(512*residual(2, 3), 9*z**9+37*z**8+72*z**7+72*z**6+2*z**5
          + 122*z**4+128*z**3+544*z**2+45*z-7)
    equal(64*residual(0, 3), (1-s)*(9*z**6+30*z**5+79*z**4+92*z**3
          + 95*z**2+6*z+9))
    cubic = 3*s**3-3*s**2+2*s-1
    equal(residual(0, 1), (1-s)*(2*s-1)*cubic)
    assert all(cubic.subs(s, q) != 0 for q in
               [sp.Integer(1), -1, sp.Rational(1, 3), sp.Rational(-1, 3)])
    equal(M*p(1)-p(3), -2*s*(1-s)**2)
    equal(M*p(3)-p(5), s*(1-s)*(2*s**3-2*s**2+3*s-2))
    equal(M*p(2)-p(4), s*(3*s-2+(1-2*s+2*s**2)*s**2)/(1+s))
    A = 1-3*s*p(3)
    equal(A, (1-s)**3+s**3*(3*s-2))
    t0 = sp.Rational(3, 5)
    gap = ((s-t0)*(2*s-1)-A*t0**2).subs(s, (y+2)/3)
    equal(225*gap, 2+20*y+5*y**2-15*y**3-3*y**4)
    print("The small-phase factorizations and odd-phase bound hold exactly.")


if __name__ == "__main__":
    verify()
