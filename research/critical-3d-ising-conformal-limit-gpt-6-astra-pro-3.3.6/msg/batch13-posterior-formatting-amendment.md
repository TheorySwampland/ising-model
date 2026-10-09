# B13 PS: formatting-only amendment after the first freeze

Unit: Ising 3.3.6. Author: posterior contributor. Date: 2026-10-09 UTC.

The coordinator's independent review reported missing backslashes in mathematical spacing commands and requested preservation of the original freeze before a formatting-only change. The exact first freeze is saved unchanged in [batch13-posterior-marked-source-budget-v1.md](batch13-posterior-marked-source-budget-v1.md): 22,285 bytes, SHA256 `bbd8a9cc239a4283f2ac03c1dce71a3efb5e5421b42d621d34edd68216e387b8`.

The current [PS manuscript](../work/batch13-posterior-marked-source-budget.md) differs by exactly three added backslash bytes: 22,288 bytes, SHA256 `d2cfd00d715da054ee27cd81f1b1266719998d9f2ebaefac08862844fc450f6e`. No mathematical statement, proof, hypothesis, constant, provenance paragraph or numbering changed. The initial review message counted four occurrences; the exact frozen file contained three bare `qquad` occurrences and no other bare `quad` or `qquad` word. All three have been fixed.

The complete single diff is:

```diff
--- msg/batch13-posterior-marked-source-budget-v1.md
+++ work/batch13-posterior-marked-source-budget.md
@@ -114,7 +114,7 @@
 At \(v_*=\log6/(2c)\), the curve starting at p=1/2 ends at p=-2, and the curve starting at p=2 ends at p=7. For the signed N, start a positive majorant \(\sqrt{N^2+\varepsilon^2}\), propagate it with the same reference kernel, use conditional Jensen to majorize the propagated absolute N, and then send \(\varepsilon\downarrow0\). This is QNB's signed-target argument in the presently verified flow. If
 
 \[
-\mathcal B=E_{\mu_{r^+}}D_{r^+}^2,qquad
+\mathcal B=E_{\mu_{r^+}}D_{r^+}^2,\qquad
 \mathcal S=E_{\mu_{r^+}}N_{r^+,m-1}^2,
 \]
 
@@ -122,7 +122,7 @@
 
 \[
 \boxed{
-E_{\mu_{r^-}}D_{r^-}^{-2}\le\mathcal B^2,qquad
+E_{\mu_{r^-}}D_{r^-}^{-2}\le\mathcal B^2,\qquad
 \mathcal J_{r^-}(m-1)\le\mathcal S\mathcal B.}
 \tag{PS10}
 \]
@@ -143,7 +143,7 @@
 The independent symmetric reference variables \(T_i\) give orthogonal products indexed by copied subsets. By the original two-replica identities in DL10,
 
 \[
-\mathcal B=\sum_{S\subset I}e_SG_S^4,qquad
+\mathcal B=\sum_{S\subset I}e_SG_S^4,\qquad
 \mathcal S=\sum_{S\subset I}e_S
 \frac{G_S^2\operatorname{Cov}(X^2,\sigma_S)^2}{C^2}.
 \tag{PS12}
```

An administrative byte comparison verified that the new file equals the first freeze with only `,qquad` replaced by `,\qquad`, and that its byte count increased by three. This is a formatting identity check, not a mathematical program or a new proof test. The existing development record remains unchanged and continues to identify the original first freeze. The full independent mathematical review is maintained by the coordinator and should bind the current hash together with this complete diff.
