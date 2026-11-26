"""Emit Lean recurrence bridges for the two cubic-interpolation charts."""
import argparse
from pathlib import Path

from sympy import ZZ
from sympy.polys.rings import ring
from generate_lean_sparse_cube_certificates import horner, VARS, emit, OUT, lean_tower
from check_sparse_cube_independent_identity import cube_equations


def representatives(w):
    r,b,c,d,e,j=ring("b,c,d,e,j",ZZ)
    z=r.zero
    o=r.one
    one=(o,z,z)
    x=(z,o,z)
    def add(a,h): return tuple(p+q for p,q in zip(a,h))
    def sc(k,a): return tuple(k*q for q in a)
    def mul(a,h):
        u,v,k=a
        t,y,l=h
        return (u*t+b*v*y+c*(v*l+k*y), u*y+v*t+c*k*l, u*l+k*t+v*y-b*k*l)
    v=(3*d,3*e,-3*o)
    s=((d+b)*w+e*(j+9),j,w*o)
    t=add(sc(2,x),s)
    p=add(add(mul(x,x),mul(x,s)),sc(-1,v))
    a=sc(3,t)
    outer=sc(9,p)
    inner=add(sc(2,mul(t,t)),p)
    rec=[sc(2,a),sc(-1,add(add(mul(a,a),outer),inner)),mul(a,add(outer,inner)),sc(-1,mul(outer,inner))]
    ms=[one,sc(3,x),add(sc(9,mul(x,x)),sc(3,v)),
        add(add(sc(27,mul(mul(x,x),x)),sc(27,mul(x,v))),sc(3,mul(v,s)))]
    for n in range(4,10):
        out=(z,z,z)
        for k,co in enumerate(rec):
            out=add(out,mul(co,ms[n-1-k]))
        ms.append(out)
    gs,_=cube_equations(w,'H')
    for f, (_,_,k) in zip(gs,ms[4:]):
        assert dict(k)=={m:9*c for m,c in f.items()}
    return rec,ms


def generate(w, *, out=OUT, share_moments=False):
    rec,ms=representatives(w)
    prefix=f"Chart{w}"
    names="b c d e j"
    ns=f"SparseCubes.Chart.{prefix}"
    header=["import SparseCubes.ChartCases","",f"namespace {ns}","",
            "set_option maxHeartbeats 0","set_option maxRecDepth 100000","",
            "variable (b c d e j : ℝ)",""]
    forms=header.copy()
    if share_moments:
        forms.insert(1, "import SparseCubes.CertificateKernel")
        forms += ["open SparseCubes.Certificate", "", "namespace Reflection", ""]
        for i, (constant, linear, _) in enumerate(ms[4:], 4):
            for coord, value in [('u', constant), ('l', linear)]:
                forms += [f"def pm{i}{coord} : Tower 5 := " + lean_tower(value, 5), ""]
        forms += ["end Reflection", ""]
    for tag,values in [('r',rec),('m',ms)]:
        for i,rep in enumerate(values):
            expr=[horner(q,VARS) for q in rep]
            if tag=='m' and i>=4:
                expr[-1]=f"9*(Certificate.w{w}G{i-4} b c d e j)"
                if share_moments:
                    expr[:2] = [f"interp 5 Reflection.pm{i}{coord} (point {names})"
                                for coord in "ul"]
            forms += [f"def {tag}{i} (b c d e j : ℝ) : Rep :=", "  ⟨"+",".join(expr)+"⟩",""]
    emit(out/f"Chart{w}Reps.lean",forms+[f"end {ns}"])
    imports = ([f"import SparseCubes.Chart1Order{i}" for i in range(4,10)] if w == 1 else ["import SparseCubes.Chart0Reps"])
    proofs=[*imports,"",f"namespace {ns}","",
            "set_option maxHeartbeats 0","set_option maxRecDepth 100000","",
            "variable (b c d e j : ℝ)",""]
    for i in range(4):
        proofs += [f"theorem rec{i} : r{i} {names} = recRep {names} {w} {i} := by",
                   "  apply rep_ext <;> simp only [r"+str(i)+",recRep,X,V,S,Rep.add,Rep.scale,Rep.mul] <;> ring",""]
    for n in range(10):
        if n<4:
            proofs += [f"theorem base{n} : m{n} {names} = initialRep {names} {w} {n} := by",
                       f"  apply rep_ext <;> simp only [m{n},initialRep,unit,X,V,S,Rep.add,Rep.scale,Rep.mul] <;> ring",""]
        elif w == 0:
            terms=[f"(r{i} {names})" for i in range(4)]+[f"(m{n-i} {names})" for i in range(1,5)]
            simpdefs=["linear4","Rep.add","Rep.mul"]+[f"r{i}" for i in range(4)]+[f"m{i}" for i in range(n-4,n+1)]+[f"Certificate.w{w}G{i-4}" for i in range(max(4,n-4),n+1)]
            proofs += [f"theorem step{n} : m{n} {names} = linear4 b c "+" ".join(terms)+" := by",
                "  apply rep_ext <;> simp only ["+",".join(simpdefs)+"] <;> ring",""]
    # Separate checked normalization identities from the short scalar evaluation proof.
    emit(out/f"Chart{w}Steps.lean",proofs+[f"end {ns}"])
    body=[f"import SparseCubes.Chart{w}Steps",f"import SparseCubes.Certificate{w}","",f"namespace {ns}","","variable (b c d e j z : ℝ)",""]
    for n in range(10):
        body += [f"theorem ev{n} (hz : z^3=b*z+c) : (m{n} {names}).eval b z = rawMoment z (variance b d e z) (skew b d e j {w} z) {n} := by"]
        if n<4:
            body += [f"  rw [base{n}]",f"  exact eval_initialRep b c d e j {w} z hz {n}",""]
        else:
            body += [f"  rw [step{n},"+",".join(f"rec{i}" for i in range(4))+"]",
                     f"  exact raw_step b c d e j {w} z hz {n-4} _ _ _ _ "+" ".join(f"(ev{n-k} b c d e j z hz)" for k in range(1,5)),""]
    body += [f"theorem excludes : Case {w} := by","  intro m x d e j hx hc hv hraw hm",
             "  let b := coeffB x","  let c := coeffC x",
             "  have h0 := hraw 0 (by decide)","  change mass m (fun _ => 1) = 0 at h0",
             "  have h1m := hraw 1 (by decide)","  have h1 : mass m x = 0 := by",
             "    simp only [mass,Fin.sum_univ_three,rawMoment] at h1m ⊢",
             "    linear_combination (1/3:ℝ)*h1m",
             "  have hk := mass_quadratic_ne m x b hm hx h0 h1",
             "  apply chartH_ne x d e j hc hx hv",f"  apply Certificate.w{w}_excludes"]
    for n in range(4,10):
        body += [f"  · have h : mass m (fun i => (m{n} b c d e j).eval b (x i))=0 := by",
                 f"      calc _ = mass m (fun i => rawMoment (x i) (variance b d e (x i)) (skew b d e j {w} (x i)) {n}) :=",
                 f"               congrArg (mass m) (funext (fun i => ev{n} b c d e j (x i) (mean_cubic x hc i)))",
                 f"           _ = 0 := hraw {n} (by decide)",f"    rw [mass_rep m x b (m{n} b c d e j) h0 h1] at h",
                 "    have hk0 := (mul_eq_zero.mp h).resolve_right hk",
                 f"    change 9*Certificate.w{w}G{n-4} b c d e j = 0 at hk0",
                 "    exact (mul_eq_zero.mp hk0).resolve_left (by norm_num)"]
    emit(out/f"Chart{w}Case.lean",body+["",f"end {ns}"])
    print(w,[sum(len(x) for x in a) for a in ms])

# Each entry gives left component, right component and coefficient for multiplication
# in the basis 1, X, X²-b. The names follow the Lean structure Rep.
COMPONENTS = (
    [('u','u',''), ('l','l','b'), ('l','k','c'), ('k','l','c')],
    [('u','l',''), ('l','u',''), ('k','k','c')],
    [('u','k',''), ('k','u',''), ('l','l',''), ('k','k','-b')],
)
NAMES = "b c d e j"
ATTRS = ["set_option maxHeartbeats 0", "set_option maxRecDepth 100000",
         "set_option linter.unusedSimpArgs false","set_option linter.unusedVariables false",
         "set_option linter.unusedTactic false","set_option linter.unreachableTactic false",
         "set_option linter.unnecessarySeqFocus false",""]

def scaled_generator(a):
    return a.startswith('m') and a.endswith('k') and int(a[1:-1])>=4

def poly(a):
    if scaled_generator(a):
        return f"(mul 5 pnine p{a})"
    return "p"+a

def data(*, out=OUT, share_moments=False):
    rec,ms=representatives(1)
    one=ms[0][0]
    b,c,*_=one.ring.gens
    atoms={'b':b,'c':c}
    for name,vals in [('r',rec),('m',ms)]:
        for k,triple in enumerate(vals):
            for coord,val in zip('ulk',triple):
                atoms[name+str(k)+coord]=val
    lines=['import SparseCubes.Chart1Reps','import SparseCubes.CertificateKernel',
           'import Mathlib.Tactic.NormNum','',
           'namespace SparseCubes.Chart.Chart1.Reflection','open SparseCubes.Certificate','',*ATTRS]
    lines += ['def neg : (n : Nat) → Tower n → Tower n','  | 0,z => -z',
              '  | n+1,z => z.map (neg n)',
              'theorem eval_neg (n) (u : Tower n) (v : Nat → ℝ) : interp n (neg n u) v = -interp n u v := by',
              '  induction n generalizing v with','  | zero => simp [neg,interp]','  | succ n ih =>',
              '    change value _ _ (u.map (neg n)) = -value _ _ u','    induction u with',
              '    | nil => simp [value]','    | cons h t ht => simp only [List.map_cons,value,ih,ht]; ring','',
              'def pnine : Tower 5 := [[[[[9]]]]]',
              'theorem eval_nine (b c d e j : ℝ) : interp 5 pnine (point b c d e j)=9 := by simp [pnine,interp,value]','']
    for a,p in atoms.items():
        if share_moments and a.startswith("m") and a[-1] in "ul" and int(a[1:-1]) >= 4:
            lines += [f'theorem eval_{a} ({NAMES} : ℝ) : interp 5 p{a} (point {NAMES}) = '
                      f'({a[:-1]} {NAMES}).{a[-1]} := rfl', '']
            continue
        scaled=scaled_generator(a)
        raw=p.exquo(9*one) if scaled else p
        lines += [f'def p{a} : Tower 5 := '+lean_tower(raw,5)]
        if a in ('b','c'):
            rhs,extra=a,''
        elif scaled:
            rhs='Certificate.w1G'+str(int(a[1:-1])-4)+' '+NAMES
            extra=','+rhs.split()[0]
        else:
            rhs=f'({a[:-1]} {NAMES}).{a[-1]}'
            extra=','+a[:-1]
        lemma=f'eval_{a}_unscaled' if scaled else f'eval_{a}'
        lines += [f'theorem {lemma} (b c d e j : ℝ) : interp 5 p{a} (point {NAMES}) = {rhs} := by',
                  f'  simp only [p{a},interp,value,point,Int.cast_ofNat,Int.cast_neg,mul_zero,add_zero,zero_add,mul_one{extra}] <;> ring']
        if scaled:
            lines += [f'theorem eval_{a} (b c d e j : ℝ) : interp 5 {poly(a)} (point {NAMES}) = ({a[:-1]} {NAMES}).k := by',
                      f'  rw [interp_mul,eval_nine,eval_{a}_unscaled]; rfl']
        lines.append('')
    emit(out/'Chart1Coefficients.lean',lines+['end SparseCubes.Chart.Chart1.Reflection'])

def order(n):
    lines=['import SparseCubes.Chart1Coefficients','','namespace SparseCubes.Chart.Chart1',
           'open SparseCubes.Certificate Reflection','',*ATTRS]
    terms=[f'(r{i} {NAMES})' for i in range(4)]+[f'(m{n-i} {NAMES})' for i in range(1,5)]
    target_rhs='linear4 b c '+' '.join(terms)
    for coord,form in zip('ulk',COMPONENTS):
        target=f'm{n}'+coord
        atoms={target}
        expr=f'(neg 5 {poly(target)})'
        for t in range(4):
            for l,r,f in form:
                ra,ma=f'r{t}'+l,f'm{n-1-t}'+r
                atoms.update([ra,ma])
                term=f'(mul 5 {poly(ra)} {poly(ma)})'
                if f:
                    var=f.lstrip('-')
                    atoms.add(var)
                    term=f'(mul 5 {poly(var)} {term})'
                if f.startswith('-'):
                    term=f'(neg 5 {term})'
                expr=f'(add 5 {term} {expr})'
        defs=','.join('eval_'+a+('_unscaled' if scaled_generator(a) else '') for a in sorted(atoms))
        # Name each scaled generator before the final combination of real-valued terms.
        scaled=[a for a in sorted(atoms) if scaled_generator(a)]
        lines += [f'private def diff{n}{coord} : Tower 5 := {expr}',
                  f'private theorem zero{n}{coord} : isZero 5 diff{n}{coord} = true := by rfl',
                  f'private theorem correct{n}{coord} (b c d e j : ℝ) : (m{n} {NAMES}).{coord} = ({target_rhs}).{coord} := by',
                  f'  have h := interp_of_isZero 5 diff{n}{coord} (point {NAMES}) zero{n}{coord}',
                  f'  simp only [diff{n}{coord},interp_add,eval_neg,interp_mul,eval_nine,{defs}] at h',
                  *[f'  have scale{a} : ({a[:-1]} {NAMES}).k = 9*Certificate.w1G{int(a[1:-1])-4} {NAMES} := rfl' for a in scaled],
                  '  simp only [linear4,Rep.add,Rep.mul'+''.join(',scale'+a for a in scaled)+']', '  linear_combination -h','']
    lines += [f'theorem step{n} (b c d e j : ℝ) : m{n} {NAMES} = {target_rhs} :=',
              f'  rep_ext (correct{n}u {NAMES}) (correct{n}l {NAMES}) (correct{n}k {NAMES})','',
              'end SparseCubes.Chart.Chart1']
    emit(OUT/f'Chart1Order{n}.lean',lines)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shared-moment-output", type=Path,
                        help="emit the curved-chart variant that shares twelve moment polynomials")
    destination = parser.parse_args().shared_moment_output
    if destination is not None:
        destination.mkdir(parents=True, exist_ok=True)
        generate(1, out=destination, share_moments=True)
        data(out=destination, share_moments=True)
    else:
        for w in (0,1):
            generate(w)
        data()
        for n in range(4,10):
            order(n)
