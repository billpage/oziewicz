"""Compare the coefficients that the 2014 FriCAS script computes by limits with the Hermite
polynomial computed here in SymPy (supplement/exponential_endomorphism.md, section 9a).

The strings in F are FriCAS 1.4.0 output (one-line form), copied from the runs of 6 December 2026
20261206-161310-sandbox-exp-of-end and 20261206-161334-sandbox-exp-of-end-rest of
src/sandbox_exp_of_end.input. Two routes that share no code: FriCAS takes limits of the
distinct-root formula (10)-(11); SymPy solves the Hermite conditions p^(k)(r_j) = e^(r_j).
The last line compares the paper's printed (79) and its correction (EE5) with FriCAS's g0.

Run:  python3 src/compare_fricas_exponential.py      (a few seconds)
"""
import re
import sympy as sp
x=sp.Symbol('x')
r1,r2,r3=sp.symbols('r1 r2 r3'); E1,E2,E3=sp.symbols('E1 E2 E3')
def P(s):
    s=s.replace('%e^(-r[1])','1/E1')
    s=re.sub(r'%e\^r\[(\d)\]',r'E\1',s)
    s=re.sub(r'r\[(\d)\]',r'r\1',s).replace('^','**')
    return sp.sympify(s,locals={'r1':r1,'r2':r2,'r3':r3,'E1':E1,'E2':E2,'E3':E3})
def hermite(roots, vals):
    n=len(roots); c=sp.symbols(f'c0:{n}'); p=sum(c[i]*x**i for i in range(n)); eqs=[]; seen={}
    for r in roots:
        k=seen.get(r,0); seen[r]=k+1; eqs.append(sp.diff(p,x,k).subs(x,r)-vals[r])
    s=sp.solve(eqs,c,dict=True)[0]; return [sp.cancel(s[ci]) for ci in c]
F={ # FriCAS 1.4.0 output, runs 20261206-161310 and 20261206-161334
'4.3':([r1,r2,r2],{r1:E1,r2:E2},[
"((r[1]*r[2]^2+(-r[1]^2-2*r[1])*r[2]+r[1]^2)*%e^r[2]+r[2]^2*%e^r[1])/(r[2]^2-2*r[1]*r[2]+r[1]^2)",
"((-r[2]^2+2*r[2]+r[1]^2)*%e^r[2]-2*r[2]*%e^r[1])/(r[2]^2-2*r[1]*r[2]+r[1]^2)",
"((r[2]-r[1]-1)*%e^r[2]+%e^r[1])/(r[2]^2-2*r[1]*r[2]+r[1]^2)"]),
'7.1':([r1,r2,r3,r3],{r1:E1,r2:E2,r3:E3},[
"(((-r[1]*r[2]^2+r[1]^2*r[2])*r[3]^3+(r[1]*r[2]^3+3*r[1]*r[2]^2+(-r[1]^3-3*r[1]^2)*r[2])*r[3]^2+((-r[1]^2-2*r[1])*r[2]^3+r[1]^3*r[2]^2+2*r[1]^3*r[2])*r[3]+r[1]^2*r[2]^3-r[1]^3*r[2]^2)*%e^r[3]+(-r[1]*r[3]^4+2*r[1]^2*r[3]^3-r[1]^3*r[3]^2)*%e^r[2]+(r[2]*r[3]^4-2*r[2]^2*r[3]^3+r[2]^3*r[3]^2)*%e^r[1])/((r[2]-r[1])*r[3]^4+(-2*r[2]^2+2*r[1]^2)*r[3]^3+(r[2]^3+3*r[1]*r[2]^2-3*r[1]^2*r[2]-r[1]^3)*r[3]^2+(-2*r[1]*r[2]^3+2*r[1]^3*r[2])*r[3]+r[1]^2*r[2]^3-r[1]^3*r[2]^2)",
"(((r[2]^2-r[1]^2)*r[3]^3+(-r[2]^3-3*r[2]^2+r[1]^3+3*r[1]^2)*r[3]^2+(2*r[2]^3-2*r[1]^3)*r[3]+r[1]^2*r[2]^3-r[1]^3*r[2]^2)*%e^r[3]+(r[3]^4-3*r[1]^2*r[3]^2+2*r[1]^3*r[3])*%e^r[2]+(-r[3]^4+3*r[2]^2*r[3]^2-2*r[2]^3*r[3])*%e^r[1])/((r[2]-r[1])*r[3]^4+(-2*r[2]^2+2*r[1]^2)*r[3]^3+(r[2]^3+3*r[1]*r[2]^2-3*r[1]^2*r[2]-r[1]^3)*r[3]^2+(-2*r[1]*r[2]^3+2*r[1]^3*r[2])*r[3]+r[1]^2*r[2]^3-r[1]^3*r[2]^2)",
"(((-r[2]+r[1])*r[3]^3+(3*r[2]-3*r[1])*r[3]^2+(r[2]^3-r[1]^3)*r[3]+(-r[1]-1)*r[2]^3+r[1]^3*r[2]+r[1]^3)*%e^r[3]+(-2*r[3]^3+3*r[1]*r[3]^2-r[1]^3)*%e^r[2]+(2*r[3]^3-3*r[2]*r[3]^2+r[2]^3)*%e^r[1])/((r[2]-r[1])*r[3]^4+(-2*r[2]^2+2*r[1]^2)*r[3]^3+(r[2]^3+3*r[1]*r[2]^2-3*r[1]^2*r[2]-r[1]^3)*r[3]^2+(-2*r[1]*r[2]^3+2*r[1]^3*r[2])*r[3]+r[1]^2*r[2]^3-r[1]^3*r[2]^2)",
"(((r[2]-r[1])*r[3]^2+(-r[2]^2-2*r[2]+r[1]^2+2*r[1])*r[3]+(r[1]+1)*r[2]^2-r[1]^2*r[2]-r[1]^2)*%e^r[3]+(r[3]^2-2*r[1]*r[3]+r[1]^2)*%e^r[2]+(-r[3]^2+2*r[2]*r[3]-r[2]^2)*%e^r[1])/((r[2]-r[1])*r[3]^4+(-2*r[2]^2+2*r[1]^2)*r[3]^3+(r[2]^3+3*r[1]*r[2]^2-3*r[1]^2*r[2]-r[1]^3)*r[3]^2+(-2*r[1]*r[2]^3+2*r[1]^3*r[2])*r[3]+r[1]^2*r[2]^3-r[1]^3*r[2]^2)"]),
'7.3':([r1,r1,r2,r2],{r1:E1,r2:E2},[
"((-r[1]^2*r[2]^2+(r[1]^3+3*r[1]^2)*r[2]-r[1]^3)*%e^r[2]+((-r[1]+1)*r[2]^3+(r[1]^2-3*r[1])*r[2]^2)*%e^r[1])/(r[2]^3-3*r[1]*r[2]^2+3*r[1]^2*r[2]-r[1]^3)",
"((2*r[1]*r[2]^2+(-r[1]^2-6*r[1])*r[2]-r[1]^3)*%e^r[2]+(r[2]^3+r[1]*r[2]^2+(-2*r[1]^2+6*r[1])*r[2])*%e^r[1])/(r[2]^3-3*r[1]*r[2]^2+3*r[1]^2*r[2]-r[1]^3)",
"((-r[2]^2+(-r[1]+3)*r[2]+2*r[1]^2+3*r[1])*%e^r[2]+(-2*r[2]^2+(r[1]-3)*r[2]+r[1]^2-3*r[1])*%e^r[1])/(r[2]^3-3*r[1]*r[2]^2+3*r[1]^2*r[2]-r[1]^3)",
"((r[2]-r[1]-2)*%e^r[2]+(r[2]-r[1]+2)*%e^r[1])/(r[2]^3-3*r[1]*r[2]^2+3*r[1]^2*r[2]-r[1]^3)"]),
'7.4':([r1,r2,r2,r2],{r1:E1,r2:E2},[
"((-r[1]*r[2]^4+(2*r[1]^2+4*r[1])*r[2]^3+(-r[1]^3-6*r[1]^2-6*r[1])*r[2]^2+(2*r[1]^3+6*r[1]^2)*r[2]-2*r[1]^3)*%e^r[2]+2*r[2]^3*%e^r[1])/(2*r[2]^3-6*r[1]*r[2]^2+6*r[1]^2*r[2]-2*r[1]^3)",
"((r[2]^4-4*r[2]^3+(-3*r[1]^2+6)*r[2]^2+(2*r[1]^3+6*r[1]^2)*r[2]-2*r[1]^3)*%e^r[2]-6*r[2]^2*%e^r[1])/(2*r[2]^3-6*r[1]*r[2]^2+6*r[1]^2*r[2]-2*r[1]^3)",
"((-2*r[2]^3+(3*r[1]+6)*r[2]^2+(-6*r[1]-6)*r[2]-r[1]^3)*%e^r[2]+6*r[2]*%e^r[1])/(2*r[2]^3-6*r[1]*r[2]^2+6*r[1]^2*r[2]-2*r[1]^3)",
"((r[2]^2+(-2*r[1]-2)*r[2]+r[1]^2+2*r[1]+2)*%e^r[2]-2*%e^r[1])/(2*r[2]^3-6*r[1]*r[2]^2+6*r[1]^2*r[2]-2*r[1]^3)"]),
'8.1':([r1,r1],{r1:E1},["(-r[1]+1)*%e^r[1]","%e^r[1]"]),
'8.2':([r1,r1,r1],{r1:E1},["((r[1]^2-2*r[1]+2)*%e^r[1])/2","(-r[1]+1)*%e^r[1]","%e^r[1]/2"]),
'8.3':([r1]*4,{r1:E1},["((-r[1]^3+3*r[1]^2-6*r[1]+6)*%e^r[1])/6","((r[1]^2-2*r[1]+2)*%e^r[1])/2","((-r[1]+1)*%e^r[1])/2","%e^r[1]/6"]),
}
N=0; bad=[]
for k,(roots,vals,gs) in F.items():
    ref=hermite(roots,vals)
    for i,s in enumerate(gs):
        N+=1; ok=sp.cancel(P(s)-ref[i])==0
        print(('ok  ' if ok else 'FAIL'), f'Exercise {k} g{i}: FriCAS limit = Hermite')
        if not ok: bad.append((k,i))
# printed (79) g0 vs FriCAS 7.4 g0
Rr=1/(2*(r2-r1))-1/(r2-r1)**2+1/(r2-r1)**3; c3=(r1-r2)**3
pr=-(r2**3*E1/c3-(1-r2+r2**2/2+Rr*r2**3)*E2); co=-(r2**3*E1/c3-(1-r2+r2**2/2-Rr*r2**3)*E2)
f0=P(F['7.4'][2][0])
print('printed (79) g0 == FriCAS 7.4 g0:', sp.cancel(pr-f0)==0, '| corrected == FriCAS:', sp.cancel(co-f0)==0)
print('CHECKS',N,'FAILURES',bad)
