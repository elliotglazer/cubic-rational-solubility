# An elliptic pencil with two binary cubic discriminants

Working argument, pending arithmetic checks. Use paper/reversebridge.tex with h=0, U,u,w independent in the sense there, d³−U=1, d≠0. We may pass to K=k(ζ) and any further prime-to-three extension. Use K as base below. Let A=A₁, A₂=bar A, ω³=A₂/A, L=K(ω). The three linear coordinates of η in L are
\[
 η=d x_0 + Aω x_1+\bar A ω^{-1} x_2,\quad {\rm Tr}\,η=3d x_0.
\]
Multiplying the surface equation by A bar A gives
\[
      Nη=x_0^3+Z^3/u.
\]
Thus for [Z:X] with X≠0 and m=(1+Z³/(uX³))/d³≠0,1 the fibre is
\[
 {\cal C}_m:\ Nη=m({\rm Tr}\,η/3)^3 .
\]
The split version Cₘ before twisting is the plane curve z₁z₂z₃=m((z₁+z₂+z₃)/3)³, with origin a coordinate flex. The cyclic permutation is a translation by an order-three Q. Indeed it permutes the flexes, and its only projective eigenvectors have all entries nonzero and either sum zero or give m=1. Hence the fibre class is ±wQ. Put Jₘ=Cₘ with its origin, φ:Jₘ→J′ₘ quotient by Q and ν dual. We seek w Kummer under φ.

Using z_i=x₀+ζ^i x₁+ζ^(−i)x₂, the split model is exactly reversebridge with d'=1, U'=1−m. Therefore [1−m] is a φ-torsion boundary and −[m] a ν-torsion boundary. Write
\[
             P_0=Z³+uX³,\qquad P_1=Z³−uU X³ .
\]
Over good primes away from 3 ramifying P₀, the cycle acts on the components of the triangle, Q is a component point, and φ-image is zero. Thus require w=0 there. At P₁ we instead have split multiplicative with Q toric so φ-image is full. At X=0 mod good primes the change of variable on the trace coordinate using Z/X gives good reduction of the j=0 model. Consequently the φ-Selmer lives on fixed S plus the variable P₁ primes. The local conditions need verification with the exact chosen old parameters, including CT lifting.

Analytic objective (see reverse-primesieve.md): after all old assignments, add m₀ arbitrarily many fixed Frobenius tests at good primes dividing P₀ simply, thus imposing zero evaluation on φ classes. Each test must split w and contain a root of P₀, hence split u since ζ belongs to K. The torsion boundary [1−m] already vanishes there. Choose any two compatible final Frobenius conditions on the residual P₀ primes by normprimes, again split w. Then one can eliminate all φ classes outside the span of [1−m] and fixed characters annihilated at those m₀ test primes. With enough tests, the only remaining fixed characters lie in ⟨w,u⟩.

Main arithmetic issue: ν-Selmer may be large because its characters are allowed at P₀. To force w Kummer using parity when φ classes are just ⟨w,1−m⟩, one would need CT on ν ordinary against itself of full rank modulo [m] or equivalent control of all possible λ-strings. The varying derivative of J[3] is [1−m], and currently the Frobenii of P₁ are not prescribed. Also need to exclude u (or deal with it) by old data or pairing.
