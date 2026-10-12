# Contraction and reachable-restriction obstructions in the CJN v2 proof

2026-10-11 UTC. Research unit **Ising 3.3.5**. This is a new source-audit supplement to Development 55, authored by /root/relative_flow_oct11. Root separately checked the star construction and its three counts, and the restricted seven-vertex construction, on the author side. Those checks are not independent review votes. This supplement does not modify the already frozen conditional energy manuscript or the earlier restricted-partition audit.

## 1. Findings and scope

Two finite constructions below show why merely restricting the auxiliary assertion in Camia--Jiang--Newman, [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), to histories that start with no restrictions does not repair the displayed induction.

First, the same-subgraph contraction equality in equation (52) can fail before any different-subgraph restriction has been imposed. For each \(k=1,2,3\), a star current has no admissible partition, while the contracted current has respectively
\[
 R(\widetilde{\mathcal G})=1,-2,16.                         \tag{CR1}
\]
The contraction can destroy a forbidden connection between the distinguished roots. It is therefore not a bijection of the partitions being counted.

Second, a seven-vertex current admits a legal history consisting of two different-subgraph branches at nonroot vertices. At that reachable node of the history, for \(k=2\),
\[
 R(\mathcal G;\mathcal L)=4,\qquad
 (-1)^{k-1}R(\mathcal G;\mathcal L)=-4.                    \tag{CR2}
\]
The same unrestricted current has
\[
 R(\mathcal G)=5-31=-26,\qquad
 (-1)^{k-1}R(\mathcal G)=26.                              \tag{CR3}
\]
We also follow a concrete same-subgraph branch from CR2 until a formerly permitted restricted edge becomes a root-to-root edge. Thus both the origin of the restrictions and their later exit from the stated induction domain are explicit.

**Neither construction is a counterexample to Theorem 1 or to the unrestricted sign claim.** The unrestricted currents in CR1 and CR3 have the asserted signs. The findings concern particular equalities and stronger auxiliary claims in the v2 proof. They do not exclude a different proof, a suitable regrouping of contributions, or a more carefully chosen reduction. In particular, a bad history allowed by the text does not prove that every possible choice of reduction is bad.

## 2. The partition convention used throughout

We use the source paper's Section 3.1 conventions. There are \(2k\) distinct physical pins, a distinguished edge \(uv\), and \(v\) is not a pin. For a current multigraph \(\mathcal G\), its odd-degree set is the symmetric difference of the pins and \(\{u,v\}\). Its labelled current edges are partitioned among \(k+1\) spanning subgraphs. An even, nonempty pin-block partition has \(n\) blocks. The first \(n-1\) subgraphs have the corresponding pin blocks as boundaries; the marked subgraph \(\Gamma_n\) has boundary \(P_n\triangle\{u,v\}\). Subsequent subgraphs have empty boundary. In addition,
\[
 u\not\longleftrightarrow v
 \quad\hbox{in }(V,E(\Gamma_n)\cup E(\Gamma_{n+1})).        \tag{CR4}
\]
The ordinary source subgraphs are identified by their pin blocks, whereas the zero-source tail is ordered. Consequently
\[
 R(\mathcal G;\mathcal L)
   =\sum_{\mathscr T\ {\rm admissible\ with}\ \mathcal L}
       (-1)^{n(\mathscr T)-1}(n(\mathscr T)-1)! .           \tag{CR5}
\]
A restriction \(\{e,f\}\) requires different subgraphs. A bracket \([e,f]\) requires the same subgraph. Labelled parallel current edges are distinct even when they come from one physical edge. No additional factorial or current-weight factor is inserted in CR5.

For both examples the underlying graph is the finite **simple complete graph** on the specified vertices. Only the stated current multiplicities are nonzero. This makes \(uv\) an underlying edge and ensures that each nonloop edge created by the stated contractions is already in the same fixed underlying graph. Zero current multiplicity is allowed; no zero value of the corresponding coupling is needed.

## 3. An unrestricted star refutes equation (52) for \(k=1,2,3\)

### 3.1. The current before contraction

Take distinct vertices
\[
 V_k=\{u,v,x,a_1,\ldots,a_{2k}\},
 \qquad J_{\rm pins}=\{a_1,\ldots,a_{2k}\}.                \tag{CR6}
\]
Neither root is a pin, and \(x\) is neither a root nor a pin. The current has multiplicity one on
\[
 xu,\ xv,\ xa_1,\ldots,xa_{2k},
\]
and zero on every other underlying edge, including \(uv\). Its center has degree \(2k+2\), every listed endpoint has degree one, and therefore
\[
 \partial\mathcal G_k
   =J_{\rm pins}\triangle\{u,v\}.                         \tag{CR7}
\]
In any boundary-admissible partition, the unique edge at \(u\) must lie in the marked subgraph: \(u\) is in \(\partial\Gamma_n\) and in no other prescribed boundary. The same argument puts \(xv\) in \(\Gamma_n\). Hence \(u-x-v\) is a marked-subgraph connection. This violates CR4, regardless of every other edge assignment or the value of \(n\). There are no admissible partitions:
\[
 R(\mathcal G_k)=0,\qquad
 R(\mathcal G_k;[xu,xa_1])=0.                             \tag{CR8}
\]

### 3.2. The current after the displayed contraction

Apply exactly equation (51) at the permitted nonroot vertex \(x\): remove \(xu,xa_1\) and insert the labelled edge \(ua_1\). The remaining current edges are
\[
 ua_1,\ xv,\ xa_2,\ldots,xa_{2k}.                          \tag{CR9}
\]
This preserves the odd-degree set. The component \(\{u,a_1\}\) is now disjoint from the component containing \(v\), so CR4 holds for every partition of the new edges, independently of their colors.

The degree-one root \(u\) forces \(ua_1\) to be marked, so its pin block contains \(a_1\). The degree-one root \(v\) similarly forces \(xv\) to be marked. Every other edge ends at a degree-one pin and must have the color of that pin's block. Thus an admissible partition is determined uniquely by an even partition of all \(2k\) pins, with the block containing \(a_1\) designated as marked.

Conversely, every such even pin partition gives an admissible edge partition. An ordinary block contributes its even number of spokes at \(x\). If the marked block has size \(2r\), it contributes \(2r-1\) spokes from pins other than \(a_1\), together with \(xv\), and hence has even degree \(2r\) at \(x\). All other boundary conditions follow from the degree-one endpoints. Every zero-source subgraph is empty. Its ordering adds no multiplicity.

This proves the claimed bijection without appealing to a cumulant theorem or to an independence baseline.

### 3.3. The three complete counts

|Order|Even pin-block types|Numbers of partitions by \(n\)|Weighted sum \(R(\widetilde{\mathcal G}_k)\)|
|---|---|---|---|
|\(k=1\)|\(2\)|\(N_1=1\)|\(1\)|
|\(k=2\)|\(4;\ 2+2\)|\(N_1=1,\ N_2=3\)|\(1-3=-2\)|
|\(k=3\)|\(6;\ 2+4;\ 2+2+2\)|\(N_1=1,\ N_2=15,\ N_3=15\)|\(1-15+2\cdot15=16\)|

For four pins, the pair containing \(a_1\) can be chosen in three ways. For six pins, a \(2+4\) partition is fixed by its two-element block, giving \(\binom 62=15\). A partition into three pairs has five choices for the partner of \(a_1\), then three choices for the partner of the least remaining pin, and one final pair: \(5\cdot3=15\). Its weight in CR5 is \(2\), not \(1\).

Together, CR8 and the table refute equation (52)'s asserted equality
\[
 R(\mathcal G_k;[xu,xa_1])=R(\widetilde{\mathcal G}_k).
\]
The lost information is concrete: expansion of any partition counted in the table restores the marked path \(u-x-v\). The original and contracted unrestricted coefficients nevertheless both obey the desired alternating sign: the former is zero, and the latter is \(1,-2,16\).

## 4. A negative restricted coefficient generated from an empty list

### 4.1. The seven-vertex current and the legal two-step history

Take
\[
 V=\{u,a,b,c,v,z,t\},\qquad
 J_{\rm pins}=\{u,a,b,c\},\qquad (u_0,v_0)=(u,v).          \tag{CR10}
\]
The nonzero physical current multiplicities are
\[
 m_{uz}=m_{ut}=2,\qquad
 m_{za}=m_{zv}=m_{tb}=m_{tv}=m_{cv}=1.                    \tag{CR11}
\]
Write \(p_1,p_2\) for the two labelled \(uz\) copies, \(q_1,q_2\) for the two labelled \(ut\) copies, and
\[
 A=za,\quad E=zv,\quad B=tb,\quad F=tv,\quad C=cv.
\]
There are nine labelled current edges. The degrees at \(u,v,z,t\) are \(4,3,4,4\), respectively, and \(a,b,c\) each have degree one. Thus
\[
 \partial\mathcal G=\{a,b,c,v\}
   =\{u,a,b,c\}\triangle\{u,v\}.                          \tag{CR12}
\]

Start with no restrictions. Equation (50) permits the pair \(A,E\), whose common vertex \(z\) is not a root. Follow its different-subgraph term. In that term, equation (55) permits \(B,F\), whose common vertex \(t\) is also not a root and whose pair has not yet been restricted. Follow its different-subgraph term. The resulting list is exactly
\[
 \mathcal L=\big\{\{A,E\},\{B,F\}\big\}.                  \tag{CR13}
\]
Neither pair contains a root-to-root edge or a self-loop. These two splits change no graph and impose no same-subgraph condition. They are actual successive choices allowed in the displayed initial nonroot reduction.

### 4.2. The forced local matching

At \(z\), every color has even degree because \(z\) is neither a pin nor a root. Since \(A,E\) have different colors, the remaining two labelled edges \(p_1,p_2\) must take these two colors, one each. There are exactly two assignments of the labels. Thus the \(u-z-v\) path with \(E\)'s color is monochromatic, while the other \(uz\) copy has \(A\)'s color. The identical statement holds at \(t\), with \(q_1,q_2,B,F\).

In particular, each of the two complete root paths has a single color. CR4 excludes both the marked color and its following zero-source color from these paths. This implication is a consequence of the actual boundaries and restrictions; it is not an assumed replacement of a half-edge by a root edge.

### 4.3. All partitions with \(n=1\)

Here \(\Gamma_1\) is marked, and its pin block contains all four pins. The degree-one pins force \(A,B,C\) into \(\Gamma_1\). The two root paths cannot be in \(\Gamma_1\) or \(\Gamma_2\), so \(E,F\) must be in \(\Gamma_3\). Exactly one \(p\) copy is in \(\Gamma_1\) and the other in \(\Gamma_3\); the same holds for the \(q\) copies. There are \(2\cdot2=4\) labelled choices.

Each choice is admissible. The marked graph consists of \(A,B,C\) and one of each pair of parallel copies, with boundary \(\{a,b,c,v\}\). Its \(u\)-component contains \(z,a,t,b\), and is disjoint from the \(v,c\) component. The graph \(\Gamma_2\) is empty. The four remaining edges in \(\Gamma_3\) form the cycle \(u-z-v-t-u\), with empty boundary. They connect the roots only in the zero-source tail slot that is excluded from CR4. Each partition has weight \(+1\).

### 4.4. All partitions with \(n=2\)

Now \(\Gamma_1\) is the ordinary source subgraph, \(\Gamma_2\) is marked, and \(\Gamma_3\) has empty boundary. Each monochromatic root path must be in \(\Gamma_1\), since either other color would violate CR4. Thus \(E,F\in\Gamma_1\).

The restrictions put \(A,B\) outside \(\Gamma_1\), and their degree-one pin endpoints exclude \(\Gamma_3\); hence \(A,B\in\Gamma_2\). The two edges \(E,F\) give even degree at \(v\) in \(\Gamma_1\), so \(C\in\Gamma_2\) is necessary for \(v\in\partial\Gamma_2\). The local matching then puts one \(p\) copy and one \(q\) copy in each of \(\Gamma_1,\Gamma_2\). The ordinary graph \(\Gamma_1\) is precisely the cycle \(u-z-v-t-u\), so it has empty boundary. This contradicts its required nonempty two-pin block.

There are no \(n=2\) partitions. Four pins allow no larger \(n\). Therefore CR2 follows from the complete count \(4-0=4\). This is a reachable different-subgraph branch with the wrong alternating sign.

## 5. Complete unrestricted count on the same seven-vertex current

This section independently checks CR3, with both restrictions in CR13 removed. It also fixes all tail-order and label multiplicities.

Let \(\alpha,\beta,\chi\) denote the colors of \(A,B,C\), and \(r,s\) those of \(E,F\), with colors numbered \(1,2,3\). At \(z\), even degree in each color gives the exhaustive local rule:

- If \(\alpha=r\), both \(p\) copies have one common arbitrary color \(\delta\in\{1,2,3\}\).
- If \(\alpha\ne r\), the \(p\) copies have the colors \(\alpha,r\), in exactly two labelled orders.

The analogous rule holds at \(t\). All three leaf edges have a source color, so they can never occupy an empty-boundary color.

### 5.1. The five \(n=1\) partitions

Here \(\alpha=\beta=\chi=1\), and parity at \(v\) forces \(r=s\). The possibilities are:

|Common value of \(r,s\)|Necessary root-separation condition|Count|
|---|---|---|
|\(1\)|Each pair of parallel edges is in color \(3\); any copy in color \(1\) or \(2\) would connect \(u\) to \(v\) through \(z\) or \(t\).|\(1\)|
|\(2\)|The local rule creates a monochromatic color-\(2\) root path.|\(0\)|
|\(3\)|Each parallel pair has one color-\(1\) and one color-\(3\) copy; either labelled order works.|\(4\)|

Thus \(N_1=5\). In the first row the ordered tail matters: putting the parallel pairs in color \(2\) instead of color \(3\) fails CR4.

### 5.2. The thirty-one \(n=2\) partitions

Here colors \(1,2,3\) mean ordinary, marked, and empty-boundary, respectively. We have \(\alpha,\beta,\chi\in\{1,2\}\). The prescribed boundary at \(v\) permits exactly
\[
 \chi=2,\ r=s
 \quad\hbox{or}\quad
 \chi=1,\ \{r,s\}=\{1,2\}.                               \tag{CR14}
\]

For \(\chi=2,r=s=1\), the root-adjacent edges \(E,F\) are outside the union of colors \(2,3\), so the local assignments below all meet CR4:

| \((\alpha,\beta)\) | Ordinary pin block \(P_1\) | Marked pin block \(P_2\) | Parallel-copy assignments | Count |
|---|---|---|---|---|
|\((1,1)\)|\(\{a,b\}\)|\(\{u,c\}\)|Each parallel pair has an arbitrary common color.|\(3\cdot3=9\)|
|\((1,2)\)|\(\{u,a\}\)|\(\{b,c\}\)|The \(p\) copies have an arbitrary common color; the \(q\) copies split colors \(1,2\).|\(3\cdot2=6\)|
|\((2,1)\)|\(\{u,b\}\)|\(\{a,c\}\)|The \(p\) copies split colors \(1,2\); the \(q\) copies have an arbitrary common color.|\(2\cdot3=6\)|
|\((2,2)\)|Impossible|Impossible|All three leaf pins would be marked, while the ordinary boundary is empty.|\(0\)|

The first three rows have the correct boundary at \(u\): it is even in every color when \(u\in P_2\), and odd in both colors \(1,2\) when \(u\in P_1\). They contribute \(21\).

For \(\chi=2,r=s=2\), root separation requires every parallel copy to have color \(1\). The local rule then forces \(\alpha=\beta=2\), giving the invalid last pin-block pattern in the table. For \(\chi=2,r=s=3\), root separation again requires every parallel copy to have color \(1\); this is incompatible with \(r=s=3\) and \(\alpha,\beta\in\{1,2\}\). Both cases contribute zero.

For \(\chi=1,r=1,s=2\), root separation forces both \(q\) copies into color \(1\), and then \(\beta=2\). The remaining choices are:

| \(\alpha\) | \(P_1\) | \(P_2\) | Assignments of \(p_1,p_2\) | Count |
|---|---|---|---|---|
|\(1\)|\(\{a,c\}\)|\(\{u,b\}\)|Any common color.|\(3\)|
|\(2\)|\(\{u,c\}\)|\(\{a,b\}\)|Colors \(1,2\), in either labelled order.|\(2\)|

This contributes \(5\). Interchanging \(z,a,p\) with \(t,b,q\) in the fully specified graph gives the other case \(\chi=1,r=2,s=1\), also contributing \(5\). This use of symmetry involves no fixed asymmetric restriction list: the list is empty throughout this section.

These are all cases in CR14. Therefore \(N_2=21+5+5=31\). There is only one ordinary source block and only one zero-source tail slot when \(n=2\), so no further ordering factor appears. Applying the weights \(+1,-1\) proves CR3. The negative signed restricted contribution in CR2 is compensated inside the unrestricted sum.

## 6. Exact transfer of a generated restriction to a forbidden root edge

Return to the reachable restricted current CR11--CR13. Choose the allowed nonroot pair \([p_1,A]\) at \(z\) and follow its same-subgraph branch. It is not one of the two existing different-subgraph pairs. Contract it as in equation (51). The new edge is \(A'=ua\), and the transferred restriction is
\[
 \{A',E\}=\{ua,zv\}.                                     \tag{CR15}
\]
The remaining vertex \(z\) has degree two, with edges \(p_2=uz\) and \(E=zv\). Since \(z\) is not a pin or root, these edges must have the same color in every boundary-admissible partition. Their same-subgraph contraction creates a labelled edge \(E'=uv\), and CR15 becomes
\[
 \{A',E'\}=\{ua,uv\}.                                    \tag{CR16}
\]
**This second contraction is the precise moment at which the restriction exits equation (43)'s stated domain.** Before it, neither edge of CR15 joins the two roots; after it, \(E'\) does.

The corresponding two operations at \(t\), first \([q_1,B]\), then the forced degree-two pair \([q_2,F]\), give \(B'=ub\), \(F'=uv\), and the restriction \(\{B',F'\}\). The two new root edges retain their distinct labels. The final nonzero current edges are
\[
 A'=ua,\ B'=ub,\ C=cv,\ E'=uv,\ F'=uv,
 \quad\mathcal L'=\{\{A',E'\},\{B',F'\}\}.                 \tag{CR17}
\]
The vertices \(z,t\) are isolated and nonspecial. This is the explicitly restricted root-edge configuration underlying Remark 3.

There is no reliance here on equation (52)'s incorrect general assertion. In this particular branch, the local rule in Section 4 gives complete control. The condition \([p_1,A]\) selects exactly one of the two labelled choices at \(z\), and leaves the two choices at \(t\), so the restricted count becomes \(2\). The following degree-two contraction preserves the complete monochromatic root path. The condition \([q_1,B]\) then selects one of the two choices at \(t\), leaving count \(1\); its degree-two contraction again preserves that path. No \(n=2\) partition exists at any of these stages by the same root-path and empty-ordinary-boundary argument.

One can also check root separation before the first contraction directly. The two differently colored \(uz\) copies are paired with \(A,E\). If \(E\)'s color is in the forbidden union, its own full \(u-z-v\) path already violates CR4 on both sides of the contraction. If it is outside that union, the other color can only enter the leaf branch ending at \(a\); its removal from \(z\) does not remove a route to \(v\) in the union. Thus the explicit branch has the required bijection even though a general pair need not.

At the end, the unique admissible partition is
\[
 E(\Gamma_1)=\{A',B',C\},\qquad
 E(\Gamma_2)=\varnothing,\qquad
 E(\Gamma_3)=\{E',F'\},\qquad n=1.                        \tag{CR18}
\]
Its weight is \(+1\). This checks the sequence of restricted counts \(4,2,2,1,1\) under the stated branch selections and contractions.

The failure of a blanket reachable-history positivity assertion occurs already at CR13, before a forbidden edge appears. The later history identifies why equation (56) cannot silently appeal to the original domain. Both facts must be addressed by any proposed repair.

## 7. The missing contraction term and the remaining low-order targets

For a general pair of distinct edges \(e_1=yv_1,e_2=yv_2\) meeting at a nonroot \(y\), the displayed contraction preserves boundary conditions and the color of the pair. It does not necessarily preserve CR4. At the level of boundary-admissible partitions, expansion of the new edge is unique. Any root connection in the contracted union lifts to one in the original union, but expansion can create extra connections through \(y\).

For the list transfer, use a new edge label \(e_*\) and replace every occurrence of \(e_1\) or \(e_2\) in \(\mathcal L\) by \(e_*\); leave every other label unchanged. We assume each original restriction is a pair of distinct labels and that \(\{e_1,e_2\}\notin\mathcal L\), as in equation (55). Thus no transferred pair asks \(e_*\) to differ from itself. Repeated copies of the same transferred condition are redundant and carry no multiplicity. Under the same-color condition, the original and transferred restriction predicates are exactly equivalent. The resulting weighted sum remains defined if \(e_*\) is a root edge, but then equation (43)'s additional sign hypothesis is unavailable.

Let \(D(\mathcal G;e_1,e_2,\mathcal L)\) be the CR5-weighted sum over partitions of the contracted graph, with this transferred list, that obey CR4 after contraction but whose expansion violates CR4. Then the exact bookkeeping identity is
\[
\begin{aligned}
 R(\mathcal G;[e_1,e_2],\mathcal L)
   &=R(\widetilde{\mathcal G};\widetilde{\mathcal L})
      -D(\mathcal G;e_1,e_2,\mathcal L),\\
 R(\mathcal G;\mathcal L)
   &=R(\widetilde{\mathcal G};\widetilde{\mathcal L})
      +R(\mathcal G;\mathcal L\cup\{\{e_1,e_2\}\})
      -D(\mathcal G;e_1,e_2,\mathcal L).
\end{aligned}                                           \tag{CR19}
\]
The graph and list may be taken loopless with distinct \(v_1,v_2\) for this identity; both constructions above already fall within that case. We make no assertion that the weighted defect has a useful sign for arbitrary data.

In the star example, every contracted admissible partition is a bad lift. Thus \(D=R(\widetilde{\mathcal G}_k)\), while both original same and different subgraph sums vanish. Even the tempting stronger claim that the signed difference \(R_{\rm different}-D\) is nonnegative is refuted by that example: the difference is the negative of CR1. Separately, Section 4 refutes nonnegativity of every individually reachable different-subgraph term. A repair needs a valid connection-preserving operation or additional cancellations between terms; the old induction does not supply them.

For clarity, define \(N_n(\mathcal G)\) to be the number of **unrestricted admissible** partitions with \(n\) nonempty even pin blocks, with exactly the ordering convention of Section 2. For distinct pins, sufficient unrestricted coefficient targets at the two orders needed by the energy proof are precisely
\[
 \begin{array}{ll}
 k=2: & N_1(\mathcal G)\le N_2(\mathcal G),\\[2mm]
 k=3: & N_2(\mathcal G)\le N_1(\mathcal G)+2N_3(\mathcal G),
 \end{array}                                             \tag{CR20}
\]
for every finite allowed current multigraph. The second multiplicity is the factorial weight in CR5. Neither the present audit nor the earlier audit proves CR20 in general. A proof that works only for an arbitrarily restricted family, or ignores the ordered zero-source tail, does not establish this target.

A correct direct proof of the corresponding coupling derivatives could also suffice without proving every individual current-coefficient inequality. The needed inputs remain the finite-model statements \(-\partial_J\kappa_4\ge0\) and \(\partial_J\kappa_6\ge0\), with their full repeated-pin and deletion scope. The root-edge subdivision reduction, its zero-coupling endpoint, and the repeated-spin reduction still need the qualifications already recorded in the conditional Development 55 package. No corrected proof of those inputs is claimed here.

## 8. Source and audit boundaries

The mathematical source re-read for this supplement was the primary v2 HTML, especially its Section 3.1 definitions, equations (50)--(56), and the initial and further reduction rules. The actual new returned block covered lines 236--393 of the 769-line HTML representation; the full body had previously been read by this author for Development 55. The author has not obtained a new complete publisher-version proof comparison or a usable correction. A limited title/correction/monotonicity search returned the same arXiv work and unrelated material; this does not establish that no correction or alternative proof exists.

The frozen [earlier restricted-partition audit](cjn-restricted-partition-audit.md) and its source companion were newly read in full, 169 and 355 LF respectively. Their observed byte identities are recorded in this supplement's source companion. That earlier audit supplied the question about arbitrary restrictions and subdivision; the constructions and counts in Sections 3--7 above are new author work. This supplement does not add or alter a review vote on any earlier frozen file.

All mathematics here was done by hand, including the finite counts. Tools were used only to retrieve and display text, write these two newly authorized files, and inspect UTF-8, hashes, line counts, and JSON. No mathematical program, enumeration program, symbolic computation, simulation, or numerical experiment was used. No other unit, existing manuscript, guide, Git object, or Git reference was modified. A separate complete nonauthor review is required before treating this supplement as independently checked.

The sharp eighth-cumulant energy development retains its explicit \(H4Mon\) and \(H6Mon\) assumptions. The original three-dimensional non-Gaussian conformal scaling-limit problem remains **OPEN**.
