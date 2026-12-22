# The distinguished 6,9 contact curve is itself everywhere locally soluble

Consider the rational equation (10) of `parameter.md` for any nondegenerate rational parameter. Write $H=h^3,\ D=9-8H,\ R=HD,\ A=(8H^2-7H+1)D,\ B=9-7H,\ t=D(3-8H)^2/81,\ W=-8(1-H)^2(3-8H)^2$. Take $h\ne0$ and require the indicated section C to be smooth.

**Claim.** The plane section C at $p=0$ has a point over every completion. This holds directly for the displayed model without any period-lattice hypotheses or auxiliary point over a cubic extension. An example with no rational point on the surface would thus supply a nonzero class of order three in the Tate–Shafarevich group of the Jacobian of C. This is only a one-way implication.

In the coordinates of `local_parameter.md` put $V=U$, and abbreviate $P=1-t,\ Q=A-tB$. The equation of C is
$$
     F=P(U^3-3RX^2U)+RQX^3
          +3q\{P(U^2+RX^2)-Q XU\}+Wq^3=0.
$$
We will use
$$
 \begin{split}
    P&=8H(63-120H+64H^2)/81,\qquad
    Q=HD(-72-264H+448H^2)/81,\\
    Q^2-4RP^2&=\tfrac{64}{81}H^2(1-H)^2(3-8H)^2(1-8H)D,\\
    Q^2-4RP^2-RWP&=\tfrac{4096}{81}H^2(1-H)^4(3-8H)^2 D .
 \end{split}
$$
At a prime of characteristic at least five, if $R,W,P,Q^2-4RP^2,Q^2-4RP^2-RWP$ are units for this integral equation, the reduction is smooth. Indeed for $\alpha+\beta=Q/P,\ \alpha\beta=R$, put $M=U-\beta X,\ N=U-\alpha X$. Then
$$
       (\alpha-\beta)F/P=\alpha M^3-\beta N^3
             +3(\alpha-\beta)qMN+(\alpha-\beta)(W/P)q^3 .
$$
The Hesse partial derivatives give the claim.

The real place follows from odd degree. First suppose $v_p(h)<0$ and put $x=1/H,\ X=1,\ q=0,\ U=Hu$. Divide F by $PH^3$ to obtain
$$
  f(u)=u^3-3r u+r b,\qquad r=9x-8,\qquad
  b=\frac{Q}{PH}=\frac{r(448-264x-72x^2)}{8(64-120x+63x^2)} .
$$
At any odd prime the coefficients are integral. Directly
$$
     f(-2)=\frac{-648x^2(1-x)(16-9x)}{8(64-120x+63x^2)},
        \qquad f'(-2)=9(4-3x).
$$
This lifts by Hensel at every odd prime, including three where $v_3(f(-2))>4=2v_3(f'(-2))$. At two with $v_2(h)\le-2$, $v_2(x)\ge6$, giving $v_2(r)=3$ and b a unit. Hence $f(2w)/8$ reduces to $w^3+1$ with simple root one.

For $p\ge5$ with h integral, use the following cases over the residue field. All simple points lift by Hensel's lemma.

* If $H\equiv0$, substitute $U=hu,\ q=h^2v,\ X=1$ and divide by $H^2$. The reduction is $56u^3/9-72+24vu-72v^3$. Use $u=0,v=-1$.
* If $D\equiv0$, substitute $U=Du,\ q=0,\ X=1$ and divide by $D^2$. The reduction has nonzero linear coefficient $-3H$ and zero cubic coefficient.
* If $3-8H\equiv0$, we have $t=0,\ R\ne0,\ A^2=4R$ in the residue field. The equation at $X=1,\ q=0$ is $U^3-3RU+RA$, with its simple root $-A$.
* In all remaining cases $R$ is a unit and $3-8H$ is a unit. Put $m=v_p(1-H),\, n=v_p(1-8H)$. Let $j=\min(v_p(P),v_p(Q),2m)$, so $P',Q',W'$ obtained by division by $p^j$ are integral and at least one is a unit. If $j<2m$ then $W'=0$ in the residue field. For $P'\ne0$ use $X=0,\ U=1,\ q=-1/3$. For $P'=0$ use $X=q=1$, giving a linear equation in U of unit slope. If $j=2m$, $W'$ and $Q'^2-4RP'^2-RW'P'$ are units by the identities above. If $P'=0$ in the residue field, the same linear equation works. If $P'\ne0$ but $Q'^2-4RP'^2=0$, take $X=1,\ q=0,\ U=-Q'/P'$, a simple root with U derivative $9RP'$. Otherwise the Hesse smoothness test holds for the divided equation, and the genus-one Weil bound applies. This treatment includes the coinciding exceptional conditions at seven.

At two with h integral,
$$
      Q/P=-D(9+33H-56H^2)/(63-120H+64H^2)
$$
is integral. For h a unit this ratio is even and R odd, giving a simple root $U=0$ at $X=1,\ q=0$ after dividing F by P. For h even take $U=hu,\ X=1,\ q=0$ and divide by $PH$. The result $u^3-3Dhu+DQ/P$ reduces to $u^3+1$.

For $v_2(h)=-1$ use $g=8H$ odd, $D=9-g,\ U=Du/4,\ X=1,\ q=0$. Now
$$
       32F/D^2=(1-t)(D u^3/2-3gu)
          +\tfrac g2\big(g^2-7g+8-(3-g)^2(72-7g)/81\big).
$$
Here t is even and the constant is $(g+1)/2\bmod2$. Take $u=0$ for $g=3\bmod4$ and $u=1$ for $g=1\bmod4$. The derivative is odd in each case.

At three with h a unit, $81P$ is a unit. Take $X=0,\ q=1,\ U=3u$ and divide F by $27P$. The expression $u^3+u^2+W/(27P)$ has simple root $-1\bmod3$.

For $j=v_3(h)\ge1$ write $n=3j$. The valuations of $P,Q,R,W$ are $n-2,n,n+2,2$, respectively. Take
$$
                       X=1,\qquad q=3^{2j}v,\qquad U=3^{j+2}u .
$$
Then $F/3^{2n+2}$ is integral. Its reduction is the sum of a unit constant and a unit times $v^3$, from $RQ$ and $Wq^3$. Choose v a fixed unit solving this reduction. The remaining constant is now divisible by three. In positive u-degree the linear term from $-3qQU$ has valuation exactly one after the division, and all other terms have valuation at least two. Dividing once more by three therefore gives a simple linear root modulo three, which lifts.

This establishes the claim. In particular the local Kummer strategy of `compressed.md` uses no global point over the singleton field for this step. The independent identity and local computations in `check_local_contact.py` and `local_contact.txt` include the negative-valuation identity and reductions at two, three and seven.
