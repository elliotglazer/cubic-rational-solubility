# The direct route for the rational additive Hesse family

**Dependency check, 22 December 2026.** Accept the [number-field statement of the finiteness theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/386.md) for abelian varieties. Then the shortest existing route in these notes is Theorem 1.2 of [A, the additive supplement](../C09/additive.tex), using [V, the valuation-two paper](../C09/wild.tex). The external statement supplies the sole remaining conjectural arithmetic premise of this route. This conclusion takes the mathematical arguments in V and A and the geometric inputs they cite as given. It is a check of their dependencies, not independent verification of those arguments or the external proof.

Let $X/\mathbf Q$ be smooth and everywhere locally soluble. Assume $X$ is projectively equivalent over $\mathbf Q(\zeta_3)$ to
$$
 D x_0^3+D^2y_0^3+U^3-h_0 V^3+
 \frac D4\big((a^2-9)V-(a^2+3)U\big)x_0y_0=0,
 \qquad D=2a(a^2+27),\quad h_0=\frac{a^2-9}{a^2+27}
$$
with $a\in\mathbf Q^\times$, $a\ne\pm3$. Under the stated input $X(\mathbf Q)\ne\varnothing$.

**Where finiteness enters.** Write $X=\{\Phi=0\}$ over $\mathbf Q$. For any number field $k$ and $t_0\in k^\times$, the cyclic threefold $\Phi=t_0 Z^3$ is smooth by the derivative in $Z$ and smoothness of $X$. The Albanese $J_{t_0}$ of its Fano surface is an abelian fivefold. The external theorem applies directly to $J_{t_0}$ over the number field $k(\zeta_3)$. Thus $\mathrm{Sha}(J_{t_0}/k(\zeta_3))[3^\infty]$ is finite, as required in A, Hypothesis 1.1, and V, §1(ii). See [C19](../C19/shaav.md) for the comparison of the two local conventions. Only the final field and twist are needed. Restriction to $k(\zeta_3)$ is injective on three-primary groups by corestriction, the signs coincide there, and finite isogeny Selmer groups transfer finiteness to the factors. Alternatively the external statement applies separately to all of them.

**Why no further conjecture enters.** V, §10 has a prime-ideal hypothesis. Theorem A.1 in the appendix to A proves exactly the required instance by taking the linear functional to be the trace, with arithmetic Frobenius and all data fixed before the two primes are chosen. The appendix uses [Kai, Theorem 3.1.1](https://arxiv.org/pdf/2209.11816#page=10) and treats its possible exceptional term. A, §§6 and 17 cover the elementary cases and the remaining valuations, invoking V, Theorem 1.1 at $v_3(a)=2$. The geometric identification is the one recalled in V, §12, including the project lemmas on line differences. Once the Albanese torsor is trivial, the polarization gives a zero-cycle of degree $5!/3!=20$ on the Fano surface. A closed point of degree prime to three gives a line meeting the branch hyperplane over that field, or lying in it. The total degree over $\mathbf Q$ is prime to three. [Alexeev–Schreieder, Theorem 1.2](https://arxiv.org/pdf/2609.15930v3#page=2) gives the rational point.

No rank-parity conjecture, BSD rank formula, uniform bound on $\mathrm{Sha}$, or later degree-reduction paper is required for this implication. The independent parity papers give alternatives if the external statement is set aside. Reduction from other cubic surfaces to this family is a separate question.
