"""Symbolic checks of the analytic part. No floating arithmetic."""
from sympy import I, Rational as F, symbols, expand, diff, factorial, harmonic, log, simplify, Poly

def check(value,label):
    if not value:
        raise ArithmeticError(label)

x,y,A,B,P,K,X,Y,r=symbols('x y A B P K X Y r')
s=1-x*x-y*y
G=expand(s**4)
lap=lambda f:diff(f,x,2)+diff(f,y,2)
polynomial=384-2304*s+(2304+96*A+192*A*B*x*x)*s**2-(128+32*B)*A*s**3+A*A*s**4
# Cartesian differentiation including every mixed derivative of order four.
L=lap(lap(G))+2*A*lap(G)+A*A*G+4*A*B*diff(G,x,2)
check(expand(L-polynomial)==0,'density')
for j in range(4):
    for k in range(4-j):
        check(Poly(diff(G,x,j,y,k),x,y).rem(Poly(s,x,y)).is_zero,'boundary jet')
check(not Poly(diff(G,x,4),x,y).rem(Poly(s,x,y)).is_zero,'jet negative control')
symbol=(A-X**2-Y**2)**2-4*P**2*X**2
product=(K**2-(X-P)**2-Y**2)*(K**2-(X+P)**2-Y**2)
check(expand(product.subs(K**2,A+P**2)-symbol)==0,'symbol')
check(expand(symbol+8*P**2*X**2-product.subs(K**2,A+P**2))!=0,'wrong operator sign')
a=256*(1+B)**2
check(all(c>=0 for c in Poly(64*a-(128+32*B)**2,B).all_coeffs()),'minimum scale')
low=384-F(2304**2,4*(2304+80*256))
check(low==F(28992,89)>300,'minimum')
print('Cartesian seed, 10 boundary jets, scaled symbol and lower bound',low)

# Derive radial cancellation order by order; check the conjugating phases.
for m in range(1,15):
    u=lambda j:(-K**2/4)**j*r**(2*j)*(log(r)-harmonic(j))/factorial(j)**2
    a1=diff(u(m),r,2)+diff(u(m),r)/r
    check(simplify(a1+K**2*u(m-1))==0,'log series')
for phase in [-1,1]:
    f=(x**3+x*y+y**4)
    step=phase*I*P
    # Conjugation by exp(-step*x) replaces d/dx by d/dx-step.
    dx=lambda z:diff(z,x)-step*z
    check(expand(dx(dx(f))+diff(f,y,2)+(K*K-P*P)*f+2*step*dx(f)-lap(f)-K*K*f)==0,'phase')
print('14 successive radial cancellations and both phase conjugations passed')
print('Negative controls: fourth jet is not zero; opposite sign changes symbol')
