# Moving planes through flex triples of the contact cubic

Use C30/local_parameter.md notation, writing R=HD and
F_A(T)=T³−3RT−RA, F_B(T)=T³−3RT−RB. For
P(T)=p₀(T³−3RT)+(q/R)T²+XT+b and U=b+RAp₀+q,V=b+RBp₀+q, the equation is

    N_A(P)−tN_B(P)=G(A,U)−tG(B,V)+Wq³=0
    G(A,U)=U³−3RX²U+RAX³+3q(U²−AXU+RX²),
    RW=A²−4R−t(B²−4R).

## Contact normalization

Set P*=1−t,C=(A−tB)/P*,K=t(A−B)²/P*² and α+β=C,αβ=R. On the contact plane U=V one obtains

    a M₀³+b' N₀³+3q M₀N₀+(W/P*)q³=0
    M₀=U−βX,N₀=U−αX,a=α/(α−β),b'=−β/(α−β).
    ℰ=−ab'W/P*=1−K/(C²−4R)=−(63−120H+64H²)/(1−8H).

Over the sign field take s=(5−8H+√((1−8H)(9−8H)))/4, so s-bar=1/s,
8H=(2s−1)(2−s)/s, D=2(s+1)²/s. Put

    α=−(2−s)(s+1)(4s²+2s+1)/(2s(s²+2s+4)), β=α-bar,
    f=(s²+2s+4)/s, g=f-bar=(4s²+2s+1)/s,
    λ=2(8−s³)/(s(s−1)), λ-bar=2(1−8s³)/(s(s−1)).

Then a f³/λ=b' g³/λ-bar=d* is rational, λ+λ-bar=−9(7−8H), λλ-bar=64Hℰ, fg=63−120H+64H².
M₀=fM, N₀=g M-bar, q=−4h d* z/(fg) gives

    z³−12 h z N(M)+Tr(λ M³)=0.

See contact_trial.py for finite checks. This is a simplification, no automatic rational solution is known.

## First moving family

On the contact cubic (degree P≤2), L₁(P)=⟨P,TP⟩ is asymptotic since
F((x+yT)P)=y³R(A−B)N_A(P). Thus P is a flex on any smooth plane section containing L₁(P).
Planes P(r)=0 form a rational normal cubic in the dual projective space.
Write P=(T−r)Q. Then N_A(Q)=τ N_B(Q), τ=t F_B(r)/F_A(r). This is another contact equation, with t replaced by τ and therefore W adjusted. At the intersection with the contact plane, Q is linear and the three flexes are indexed by w with F_A(w)=τ F_B(w). Conversely, to contain the first tangents at three distinct collinear P, a linear form η defining the plane has η(P) and η(TP) proportional on quadratics. Its coefficients are in geometric progression. The sign cover of this flex triple has equation, up to constant factors,

    (A F_A(r)−tB F_B(r))²−4R(F_A(r)−tF_B(r))²,

generically a sextic, posing a variable-sign obstacle to applying C21/pencil.tex.

## Other flex triples, exploration

The other asymptotic tangent L₂(P) has expected Plücker degree 9 (both together are cut by the quintic Hessian condition with a fixed transversal). Counting diagonal overlap 2 for like directions and 3 for opposite directions suggests 9−2=7 L₂(P)-L₂(Q) pairs and 6−3=3 L₂(P)-L₁(Q) pairs through generic P. Assuming these multiplicities and transversal residual intersections, removing the mixed pairs leaves 4, hence two pure L₂ triples through P, projectively a conic in the contact dual plane. This is heuristic pending exact calculation.

For that calculation set y=U+q at contact, u=t(B−A)/P*², p=u(V−U), and take the plane

    U+q=wX+c q+(t/P*+u m)(V−U).

Put y=wX+cq. Then F/P*=F₀+3pF₁+3p²F₂+O(p³), where

    N=RX²+CXq+q²,
    F₀=y³−3Ny+RCX³+6RqX²+3Cq²X+(C²−2R−K)q³/R,
    F₁=m(y²−N)+Xq,
    F₂=(m²−1/K)y.

The first family has w=−r, c=2−w²/R. flex_conic.py checks the binary Hessian divisibility condition for separable F₀. Over F₁₀₁ the remaining solutions number around 200, consistent with two more curve components.

## Exact second moving family

This bypasses the earlier incidence count. Take $d=\alpha-\beta$, $\Delta=d^2=C^2-4R$, $\ell=(K-\Delta)/R=-W/P^*$, and $\gamma=(1+t)P^*/(t(B-A))$. Write
$$
  U_0=U-t(V-U)/P^*,\quad M=U_0-\beta X,\quad N=U_0-\alpha X,\quad
  p=t(B-A)(V-U)/(P^*)^2,\qquad a=\alpha/d,\quad b'=-\beta/d.
$$
Then $U_0=aM+b'N,\ X=(M-N)/d$, and the full surface is
$$
 F/P^*=aM^3+b'N^3+3qMN-\ell q^3+
       3pXq-3p^2(U_0+q)/K-\gamma p^3/K .
$$
Choose $u,v$ with $uv=1/\ell$. Put
$$
 r=(\ell\beta u-d)/K,\qquad s=(\ell\alpha v+d)/K,
 \qquad x=M+r p,\quad y=N+s p.
$$
Take the plane $q=u x+v y$, so in unshifted coordinates its last coefficient is
$$
          j=ur+vs=\{\beta u/v+\alpha v/u-d(u-v)\}/K.
$$
Its section is exactly
$$
 F/P^*= A_1 x^3+B_1 y^3+D_1 p^3+3\Gamma pxy,\qquad
 \begin{cases}
 A_1=a-\ell u^3,\\
 B_1=b'-\ell v^3,\\
 D_1=-ar^3-b's^3+3(ar+b's)/K-\gamma/K,\\
 \Gamma=-j+(v-u)/d .
 \end{cases}
$$
Indeed the mixed terms at $p=0$ vanish by $\ell uv=1$. The coefficients of $p x^2,p y^2$ vanish by
$ar+us=u/d,\ vr+b's=-v/d$, and those of $p^2x,p^2y$ vanish by $us=(a+u)d/K,\ vr=-(b'+v)d/K$. The other coefficients follow by evaluation along the three axes and the remaining mixed term. Thus these plane sections have a constant flex sign $\chi\Delta$, since the flex triple at $p=0$ is $A_1 x^3+B_1 y^3=0$, with x,y interchanged by the sign of $\Delta$. Over the sign field the parameter u is free. Over the base it suffices to impose $v=\bar u$. In the original $w,c$-coordinates the conic is
$$
    (K-\Delta)(w^2-C w+R)+R\Delta(c-1)^2=0.
$$
This follows by $w=(\beta u+\alpha v)/(u+v)$ and $c=1+1/(u+v)$. The finite search conic_fit.py found this component before the displayed identities supplied the direct proof.
