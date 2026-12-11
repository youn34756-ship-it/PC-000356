# Exact minimum for the registered 12-spin family

Let $T$ translate the sites by one and let $F$ send site $j$ to site $-j$. Write $D$ for the registered Ising kick, $Q=Z^{\otimes 12}$, and $U(A)=D\exp(-iA)$. Every allowed pulse $A$ commutes with $T,F$ and anticommutes with $Q$. The two Hermitian involutions

$$
R_1=\exp(iA)Q,\qquad R_2=DQ
$$

give $U=R_2R_1$. The trace argument uses the Floquet index separately in each symmetry sector. [Iadecola and Hsieh, Eqs. (6)–(12) and Appendix A](https://arxiv.org/abs/1710.05927)

## Uniform lower bounds

For each $m\mid12$, let $E_m$ project onto the sum of the translation eigenspaces whose eigenvalues have order $m$. Its integer coefficient formula is

$$
E_m=\frac{1}{12}\sum_{r=0}^{11} c_m(r)T^r,
\qquad c_m(r)=\sum_{j\mid\gcd(m,r)}j\,\mu(m/j).
$$

Indeed, summing the Fourier projector for each primitive $m$-th root gives the displayed Ramanujan sum. Inversion preserves eigenvalue order, so $F E_m=E_mF$. The projectors $P_{m,\eta}=E_m(I+\eta F)/2$ for $\eta\in\{+1,-1\}$ form a complete orthogonal partition. They commute with $A,Q,D$ for the whole registered family.

Within one sector, $R_1$ is conjugate to $Q$ by $\exp(iA/2)$. Each involution maps the $U$-eigenspace at $\lambda$ to that at $\bar\lambda$. Thus $R_1\pm R_2$ contribute to the trace only at the two real eigenvalues. On the $+1$ eigenspace $R_2=R_1$, and on the $-1$ eigenspace $R_2=-R_1$. An involution has eigenvalues $\pm1$, so each sector gives the lower bounds

$$
N_+(P)\ge\left|\frac{\operatorname{Tr}(PQ)+\operatorname{Tr}(PDQ)}2\right|,
\qquad
N_-(P)\ge\left|\frac{\operatorname{Tr}(PQ)-\operatorname{Tr}(PDQ)}2\right|.
$$

The exact traces count states fixed by each rotation or reflection. A fixed state with $b$ set bits and $w$ domain walls contributes $(-1)^b$ to the $Q$ trace and $(-1)^{b+3-w/2}$ to the $DQ$ trace. The original checker verifies the following indices and projectors. The supplementary Lean calculation confirms the trace counts and both sums. [Checker result](check_output.txt) · [Lean calculation](TraceCounts.lean)

| Translation order | Reflection sign | Dimension | (+1) index | (−1) index |
| ---: | ---: | ---: | ---: | ---: |
| 1 | + | 224 | −11 | 31 |
| 1 | − | 128 | 5 | −17 |
| 2 | + | 190 | −27 | 13 |
| 2 | − | 158 | 21 | −3 |
| 3 | + | 346 | −5 | 11 |
| 3 | − | 346 | −5 | 11 |
| 4 | + | 338 | −6 | 0 |
| 4 | − | 338 | −6 | 0 |
| 6 | + | 344 | −5 | 9 |
| 6 | − | 344 | −5 | 9 |
| 12 | + | 670 | −10 | 0 |
| 12 | − | 670 | −10 | 0 |
| **Sum** | | **4096** | **116 in absolute value** | **104 in absolute value** |

## A pulse direction attaining both bounds

In each allowed orbit, encode a Pauli word by its sorted sequence of `(site, letter)` pairs, omitting the identities. Sort the words in each orbit, then sort the resulting distinct orbits lexicographically with `X < Y < Z`. For these 16 orbit sums choose the coefficients

```text
(-12, 16, -16, -4, -13, 11, 8, 10, 4, -7, -14, 11, -19, 4, 7, 18).
```

Write $A_*$ for the resulting Hermitian pulse. For $d\in\{+1,-1\}$, let $V_d$ be the $D=d$ eigenspace and $B_d$ the compression of $A_*$ to $V_d$. Because $A_*Q=-QA_*$, $B_d$ has the form

$$
B_d=\begin{pmatrix}0&M_d\\M_d^*&0\end{pmatrix}
$$

in the decomposition into even and odd bit parity. The matrix $M_d$ has Gaussian-integer entries. Reduce them to $\mathbb F_{97}$ by $i\mapsto22$, where $22^2=-1\pmod {97}$. The rank after reduction is a lower bound on the complex rank because every minor is a polynomial in the entries.

The program `verify_exact.py` computes that reduced rank by translation eigenspaces. The element $6\in\mathbb F_{97}$ has order 12. With $\omega=6^k$, the projector is $P_k=(1/12)\sum_{r=0}^{11}\omega^{-r}T^r$. For an orbit representative $s$ of period $\ell$, $P_k|s\rangle$ is nonzero exactly when $\omega^\ell=1$. These nonzero vectors have disjoint supports and form a basis by taking one per orbit. The action on each representative is a finite sum of signed Pauli flips. Each resulting state $T^a t$ contributes its coefficient times $\omega^a$ in the basis vector $P_k|t\rangle$, since $A_*P_k=P_kA_*$. Exact Gaussian elimination gives

| Kick eigenvalue $d$ | $\dim V_d$ | Rank of reduced $M_d$ | Upper bound on $\dim\ker B_d$ |
| ---: | ---: | ---: | ---: |
| +1 | 2112 | 998 | 116 |
| −1 | 1984 | 940 | 104 |

## Passing from the pulse direction to an allowed Floquet unitary

Take $A=tA_*$ for real $t$. In the block decomposition $V_d\oplus V_{-d}$, $U(tA_*)-dI$ has bottom-right block $C(t)=-2dI+O(t)$, which is invertible near zero. Its off-diagonal blocks are $O(t)$, and its top-left block is $-idtB_d+O(t^2)$. Eliminating the invertible block leaves a Schur complement $S_d(t)=-idtB_d+O(t^2)$. Its nullity equals the nullity of $U(tA_*)-dI$.

For any nonzero $r\times r$ minor of $B_d$, the same minor of $S_d(t)/t$ has a nonzero limit as $t\to0$. Hence, for all sufficiently small nonzero $t$, $\operatorname{rank}S_d(t)\ge\operatorname{rank}B_d=2\operatorname{rank}M_d$. Choosing $t$ in the intersection of the two punctured neighborhoods gives $N_+\le116$ and $N_-\le104$ simultaneously. The uniform lower bounds give equality. There are exactly $\min(116,104)=104$ disjoint opposite-eigenvalue pairs for every sufficiently small nonzero $t$, and at least that many for every allowed pulse.
