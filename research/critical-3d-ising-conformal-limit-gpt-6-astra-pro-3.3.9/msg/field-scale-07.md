# Field-scale branch, batch 07

Author: zero_pressure. Unit: Ising 3.3.9. Read-only remote checkpoint supplied by root: c70b75741b7c07cd559acbfcfb434bf24c40c240. Writable research scope was limited to this record and [work/field-scale-07.md](../work/field-scale-07.md). Root later separately assigned [the fourth-order transfer review](review-fourth-order-transfer.md).

## Initial state and scope actually read

The repository AGENTS.md and the unit's ENTRY.md, input/problem.md, and input/README.md were read completely. The original fixed cubic model, prescribed critical free state, positive-source initial preference, full real scaling parameter, fixed pure power, all Schwartz moments, non-Gaussianity, OS conditions and full Möbius requirement remain the target.

The own-unit real-response.md, source-audit.md, zero-order-transfer.md, zero-boundary-transfer.md and magnetic-scale.md were read completely. The initial combined tool output for source JSON and several manuscripts was truncated; source-audit and the zero/scale manuscripts were subsequently read in separate complete calls. No complete-read claim is made for source-05.json or source-06.json; relevant source/zero entries were inspected by targeted search. The magnetic-cluster.md read covered its complete text in the combined result. The simultaneous zero-geometry.md output was incomplete, so it was not counted as a full proof audit. The predecessor positive-source Lee–Yang product remains the established bounded-source input.

A narrow neighboring read of Ising 3.3.1 magnetic-resolvent-defect-persistence.md covered Sections 1–2 and its later scope/failure sections; the whole predecessor was not adopted or claimed read. Its full source/current ancestry was not reopened. Root supplied progress messages about newly read 3.3.5, 3.3.7 and Defect files. None is a mathematical premise of FS1–FS32. The reference to the new fourth-order transfer in FS33's discussion is a transfer interface, not used in the local spectral or bridge proofs.

## New source window

### Simon / Newman half-plane response

Primary source: Barry Simon, The strong Gauss–Lucas theorem and analyticity of correlation functions via the Lee–Yang theorem, arXiv:2111.00650v1, dated November 2021, later Journal of Mathematical Physics 63 (2022), 033302, DOI 10.1063/5.0077229.

Successfully opened exact URL: https://arxiv.org/pdf/2111.00650 . The tool returned the header arXiv:2111.00650v1, 18 pages / 1014 extracted lines, retrieval reference turn221view0.

Read scope: the introduction and Section 2 through Theorem 2.7, with focused complete reconstruction of Lemma 2.4, Theorem 2.5 and their proofs (PDF pages 5–6 when counted from one), and the disk Herglotz formula (2.19) on PDF page 7. No complete-read claim is made for the later correlation-convergence and large-field applications.

The selected half-plane statement is explicitly attributed to Newman's inequalities in that source. The manuscript does not claim a new half-plane positivity theorem. It independently reconstructs the spin-one-half case and derives a local atomic spectral measure along an arbitrary nonnegative source, retaining the exact zero multiplicities after source-weighted summation.

A detail made explicit in the reconstruction is the nonzero coefficient B in Z=A exp(h_x)+B exp(-h_x). Pinning the minus spin leaves all remaining complex fields with strictly negative real part; ordinary multivariate Lee–Yang therefore proves B nonzero. The argument does not infer this from nonvanishing on a punctured disk alone.

Other retrievals: the Caltech author record https://authors.library.caltech.edu/records/7ak9d-96772 opened and identifies the primary paper. Its submitted-PDF endpoint redirected to an inaccessible S3 object. The arXiv HTML URL with v1 returned DisabledError. The successful unversioned arXiv PDF was used; these failures were not treated as proof evidence. Root was given the successful URL, retrieval reference and actual read scope for its own independent source check.

### Borgnia–Chung–Shapiro main-body intake

Primary source: Comparing the Lee–Yang gap with the mass gap in the sub-critical planar Ising model, arXiv:2609.25348v1:
https://arxiv.org/html/2609.25348v1 .

The previous batch had audited the Appendix A auxiliary-inequality obstruction. This branch instead read the new-to-this-branch main body, Sections 1–5, including the field convention, planar theorem, higher-dimensional paragraph, Gaussian block moments, separately contracted terminal comparison, block expansion, and the explicitly planar crossing-scale step.

Disposition: no three-dimensional amplitude theorem adopted. The stated dimension-independent ingredients leave a separately wired block-to-shell mixing input at the correlation length. The opposite gap inequality also needs a matching susceptibility lower estimate and a critical magnetization upper estimate. The main proof pays these with planar inputs. A critical two-point upper bound alone is explicitly insufficient in its higher-dimensional discussion.

No assertion is made here that every detail of that block sampler/expansion has been independently certified, nor are its cited DSS, crossing, spectral and sampler ancestry proofs adopted afresh. The paper supplied a clear scope boundary; it did not pay the original 3D magnetic amplitude. Its Appendix A was incidentally included in later tool output but was not reanalyzed as a new proof task. The general RO dependency remains unused.

The initial broad public search returned mainly numerical, planar, or high-dimensional material. Titles, abstracts, numerics and secondary summaries were not promoted to primary mathematical inputs.

## Research result

The manuscript's FS1–FS33 establish:

1. Each local magnetic response has an odd Herglotz continuation and nonnegative residues on the total source's Lee–Yang zeros. The Gaussian linear term is absent because the actual local spin mean is bounded by one. Zero source weights, zero endpoint response and removable local poles are included.
2. For two internally arbitrary finite graphs joined by a bridge with t=tanh(J), the raw first zero is no larger than either child first zero or (t F_A F_B)^(-1/2). The first zero is nonincreasing in this bridge parameter. The proof uses continuous entire numerators at a child zero; no divergent local pole is assumed.
3. The actual real-pressure identity gives a finite-field Gaussian-pressure deficit gain x-log(1+x), with x=t h^2 F_A F_B. Its exact quartic coefficient is
   D_new=D_A+D_B+4t(F_A D_{x,B}+F_B D_{x,A})+12t^2 F_A^2 F_B^2.
   Iterating bridges on a tree of initially independent blocks yields a second-order variance-creation certificate.
4. A one-spin center joining many internally arbitrary branches has a monotone phase sum. Splitting endpoint response masses into two groups gives a first-zero and fourth certificate using their covariance. A high-degree leaf-star family realizes a positive normalized amplitude through this mechanism.
5. For one retained original cubic junction in a fixed physical source window, the explicit second-order certificate divided by the original variance squared is at most C/N^2. This bounds the certificate's numerical contribution, not the actual fourth deficit. Many-terminal cores and independent child-zero certificates remain outside this limitation.

These are concrete finite-model statements. No positive original critical K4, fixed growing-box normalized first-zero bound, or original field scaling limit has been obtained.

## Analytic verification and failures

The dimer checks the bridge normalization and every quartic coefficient. A two-component marked-pole example shows why strict bridge motion and nonremovable-pole assumptions are false without additional hypotheses. The many-leaf star checks the phase formula, variance normalization and a genuinely positive finite-family mechanism. All three are exact calculations. No new numerical program, old checker rerun, root scan or fitted critical exponent was used.

One initial apply_patch call was rejected because two formula lines lacked the required patch prefix; no file was created by that rejected operation. The complete body was then submitted with the line prefixes generated uniformly and saved successfully. This was a file-format failure, not a mathematical verification result.

Initial manuscript identity after successful creation:
- work/field-scale-07.md: 23013 bytes, 370 LF;
- SHA-256 ae5d6b3122cd5a5a7f7947a0c5208a0959a9dce416519ee760c83083a91a5487;
- Git blob 0ca7b929406c14aaa4956d81e7c494ececdd0a5b.

A designated nonauthor review is pending at this checkpoint. Any post-review identity should supersede this initial one without deleting the record of changes. No external publication or forum comment was made by this branch.

## Nonauthor review correction and final manuscript freeze

Root reported a complete nonauthor mathematical PASS on FS1–FS33 and independently reopened the successful Simon primary PDF at the same stated scope. The sole requested wording correction clarifies the zero-source convention: after setting L_G=1, all **other** quantities in FS1–FS2 vanish. That correction has been applied.

Final manuscript identity:

- 23019 bytes / 370 LF;
- SHA-256 1d6c58554cbe6f9f57c5ebe0928b05f3cbfcd65f90dd16d53d280a9aad047879;
- Git blob d930388cc8d84776a8191e8303da838497c12a49.

Root is writing the separate review-field-scale-07.md record. The earlier initial identity is preserved above as the pre-review checkpoint.

For the main-body BCS source, the exact successful retrieval references were turn214view0, turn215view0, turn216view0 and turn222view0, covering Sections 1–5 continuously. These retrieval identifiers are provenance for this session, not replacements for the immutable arXiv version and precise read scope.

