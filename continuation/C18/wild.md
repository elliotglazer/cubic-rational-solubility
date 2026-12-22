# When the first character vanishes at three

C18, 22 December 2026. This refines `paper/alocal.tex:20–179` for the remaining ordered diagonal case in C14 and C15. Use $K=\mathbf Q_3(\zeta)$, $\lambda=\zeta^2-\zeta$ and **depth** $\nu(\lambda)=1$, so $\nu(3)=2$. Assume the coordinates and diagonal hypotheses there. Normalize the pairs so that $\nu(s)\ge0$ and $s\equiv1\bmod3$ for a unit $s$. Thus
$$
             x=(1+s^3+\lambda v_0)/2,\quad
             y=(1-s^3+\lambda v_0)/2,\quad
             \bar x=1-y,\qquad s,v_0\in\mathbf Q_3 .
$$
Suppose $\alpha=0$ locally. Equivalently $p=q=0$, so $x,y,x-1,y-1$ have the same cube class $l$. This class is invariant under conjugation. The second additive character $\beta$ is unchanged by any permitted frame adjustment $\beta\mapsto\beta+c\alpha$.

**Claim.** The local character $\beta$ is nonzero precisely in these two cases.

1. The coefficient $s$ is a nonunit, $y$ is integral and $\nu(s)=2$. In this case $\nu(\lambda v_0)\ge5$, both labels agree with $1/2$ to depth at least five, and their difference has depth six. Here $l=[4]$.
2. The coefficient $s$ is a unit, $y$ is integral and $\nu(y)=6$. Here $\nu(x-1)=6$, and $l=0$.

In both cases $\beta$ spans the unramified line. In ordinary $3$-adic valuation the two thresholds are $v_3(s)=1$ and $v_3(y)=3$, respectively.

## Character formula over a finite field extension

Set $F=K(\sqrt[3]x)$. There is no need to adjoin the maximal unramified extension in this case, since all the label differences are already cubes over $F$. By the calculation of `alocal:character`, restriction of $\beta$ to $F$ equals, up to a nonzero scalar, the class
$$
      B=L(x/y)-L((x-1)/(y-1))+L(x)-L(y),
      \qquad L(t)=\left[\frac{1-\zeta\sqrt[3]t}
                                   {1-\zeta^2\sqrt[3]t}\right].
$$
Indeed normalize the scalar first action to zero. The remaining first character $\rho$ is a multiple of $[x\bar x]$ and also vanishes over $F$. The branch-difference evaluation at the second digit then has all linear terms zero, exactly the situation used for that calculation. All arguments and their complements are cubes there. Use the two identities of that proof,
$$
         L(1/t)=2[\zeta]-L(t),\qquad L(1-t)=[\zeta]-L(t).
$$
Restriction to $F$ is injective on the anti-invariant subspace, since the only possible kernel on cube classes is $\langle l\rangle$, invariant. Thus a test over $F$ detects $\beta$.

For a cube root $a$ of depth at least two one has
$$
        L(a^3)=[1+\lambda a],
$$
since the exact representative is $1+\lambda a/(1-\zeta^2 a)$ and relative depth greater than three is invisible by logarithms. This is zero for $\nu(a)>2$. When $\nu(a)=2$ and $F$ has residue field $\mathbf F_3$, it is the class of $1+\lambda^3 u$ with $u=\overline{a/\lambda^2}\ne0$ in the residue field. Such classes span the unramified line, and their addition is addition of the leading residue. For example substitution $1+\lambda z$ for a proposed cube root gives the separable residue equation $z^3-z=u$.

## Integral labels

If $s$ is a nonunit and $y$ is integral, then $x,y$ have residue $1/2=-1$. In fact $\lambda v_0$ has odd depth or is zero, so integrality forces depth at least one. The ratio $-x/(x-1)$ is a cube with residue one. A nontrivial cube with residue one over $K$ differs from one to depth at least four, since cubing at the first unit grade gives the zero residue $z^3-z$ at depth three. Hence $\nu(\lambda v_0+s^3)\ge4$. As $\nu(s)\ge2$, oddness gives $\nu(\lambda v_0)\ge5$. Thus $l=[1/2]=[4]$. The extension $F=K(\sqrt[3]4)$ is totally ramified since $\sqrt[3]4-1$ has depth $2/3$.

The roots of $x,y$ may be taken to agree to depth at least four since $x/y$ differs from one to depth at least six. Their fractional linear values agree modulo cubes, the denominators being units. Set $r=-s^3/y,\ r'=-s^3/(y-1)$. The first two arguments of $B$ are $1-r,1-r'$, so $B=-L(r)+L(r')$. For $\nu(s)>2$ both terms vanish. For $\nu(s)=2$, the roots $-s/\sqrt[3]y$ and $-s/\sqrt[3]{y-1}$ have depth two and after division by $\lambda^2$ their residues are $u,-u$ with $u=\overline{s/\lambda^2}$. The resulting coefficient $-2u=u$ is nonzero, proving (1).

For a unit $s$ and integral $y$, the norm restriction in `scalarplane:one` gives $\nu(y)=\nu(x-1)\ge3$. At equality $x/\bar x$ differs from one to depth exactly three, contradicting $p+q=0$. Indeed $x-\bar x=y-\bar y$, and conjugation negates the nonzero depth-three residue. Thus $x$ is a cube and $l=0$. In particular $F=K$ and $\nu(y)$ is a multiple of three at least six. The two identities reduce the character to
$$
                  B=-L(y/x)-L(\bar y/(1-y))-L(\bar y)-L(y).
$$
Every term is zero if $\nu(y)>6$. At equality the four roots have depth two with the same leading residue after division by $\lambda^2$, since $x,1-y$ have residue one and conjugation fixes the residue of a depth-two unit after this division. Hence the coefficient is $-4\overline{\sqrt[3]y/\lambda^2}\ne0$. This proves (2).

## Poles

If $y$ is nonintegral, $m=-\nu(y)=-\nu(x)$ is positive and odd. The cube $x/(x-1)$ differs from one to depth $m$, forcing $m\ge5$. The two ratios $x/y,(x-1)/(y-1)$ differ to depth at least $2m$. Taking the roots close to one by logarithms gives agreement to depth at least $2m-2$. The two fractional linear values agree relatively to depth at least $2m-3$, using the determinant of depth one and the two linear factors of depth one at these roots. The roots of $x,y$ have depth $-m/3$ and agree relatively to depth at least $m-2$. Their fractional linear values agree relatively to depth at least $1+m-2+m/3>3$. Both differences vanish, concluding the proof.

This argument restricts the local models requiring a second or third Kummer comparison. It does not supply those comparisons by itself.

## A consequence when the first character is ramified

There is an analogous exact depth test in the deep integral two-pair case with $h=[y]$ ramified anti-invariant, $\nu(y)>3$. Then $\alpha$ spans $h$ and $\beta$ is well defined modulo $h$. In a frame normalized so that $\beta$ is unramified, it is **nonzero if and only if $\nu(y)=6$**. Indeed $\nu(y)$ is a multiple of three, since $h$ is anti-invariant and the valuation character invariant. The two close gaps are the only nonzero finite difference classes, up to sign, since $x$ and $y-1$ are cubes. Over $F=K(\sqrt[3]y)$ the entire first normalized action vanishes, including $\rho$ since $[x\bar x]=0$. The same calculation of the second digit thus gives
$$
              B=-L(y/x)-L(\bar y/(1-y))-L(\bar y)-L(y).
$$
The extension $F/K$ is totally ramified because its defining class is ramified. Consequently the unramified line remains nonzero by restriction. All four arguments are cubes over $F$, and the four roots have the same leading residue after division by $\lambda^2$ when the depth is six. This uses that conjugation fixes the residue of the ratio of $y$ to $\lambda^6$, and residual cubing is injective. The sum of the four contributions has coefficient $-4$ times this nonzero residue, still nonzero. For a larger depth each term vanishes as above. This proves the assertion by injectivity on the unramified line. In particular the case $\beta=0$ here has gaps of depth at least nine.
