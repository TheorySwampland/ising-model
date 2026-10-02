# Coulomb Point Insertion Reference

旧 thermal bootstrap 答复中的点插入候选反例与 regulator 限制。出处及材料性质统一见 [README.md](README.md#thermal-bootstrap-audit)。

## Coherent-State Obstruction

The bounded-point extension fails under the selected UV/IR bounds alone. The massless Gaussian free field \(C(r)=(4\pi r)^{-1}\) satisfies those bounds and all retained positivity assumptions, but \(T_t\) is unbounded.

Normalized coherent states give
\[
\langle E_\varepsilon,T_tE_\varepsilon\rangle
=\sqrt{2I_\varepsilon/e},\qquad
I_\varepsilon=\frac{\log(1/\varepsilon)}{4\pi t}+O_t(1)\to\infty.
\]

## Regulator Limitation

原可读答复只列出以下两项限制，没有完整证明：

* Independent RP multipliers cannot approach the identity while having summable tails: their covariances obey \(rD(r)\) nonincreasing.
* Massive Gaussian multiplication loses the Ising pairing bound needed by the current proof.

## Relation to the Current Proof

正式的 summable-tail 点插入推导及其符号见 [point-operator-rotation.md](../work/point-operator-rotation.md)；径向一维可积尾部推广与特殊 Coulomb 分支见 [euclidean-tangent-field.md](../work/euclidean-tangent-field.md)。本文件只补录上述候选障碍，不重复已有推广估计。
