"""Editorial repair of this agent's open preparation; no mathematical execution."""
from pathlib import Path

path = Path(__file__).with_name("preparation.md")
body = path.read_text()
expressions = [
    r"M_w=\sum_z w_z\sigma_z",
    r"V=\mu M_w^2>0",
    r"\pi_w(a,b)=w_aw_bG_{ab}/V",
    r"z_1,z_2",
    r"K_G(z_1+z_2+m_1+m_2)",
    r"K_H(m_1+m_2)",
    r"j=\sum_{k<\nu}(L_k-L_{k+1})g_k",
    r"0\le g_k\le1",
    r"j\le\mathbf1_A\xi",
    r"j\le B",
    r"E[jK_G(N;\cdot)\mid\beta]/E[j\mid\beta]",
    r"\eta=\mu\otimes\mu",
    r"h_w\eta",
    r"h_w=E_{\mathcal B}[\rho\mid\sigma^1,\sigma^2]",
    r"\rho=V^{-1}\sum_{D\in\mathcal C(\Omega)}W_D^2",
    r"\mathcal B",
    r"E_\eta h_w=1",
    r"\|h_w\|_2^2\le3-2\delta\le3",
    r"h_{\mathfrak F}=h_w E_{\rm natural}[j\mid\sigma^1,\sigma^2]\le B h_w",
    r"\mu M_w^{2r}\le(2r-1)!!V^r",
    r"r\ge1",
    r"v\le w",
    r"\mathsf C_N=\sum_K W_K^2",
    r"U=M_w^1M_w^2/V",
    r"\mathsf C_N^2/V^2\le E[U^2\mid N]",
    r"U^2",
    r"V/W^2",
    r"v_\beta\le w\mathbf1_{E_\beta}",
    r"X_N=\mathsf C_N/V",
    r"G_{ab}",
    r"2\lambda^2/V",
    r"\lambda^2/V",
    r"105\sqrt3",
    r"cN^{4/3}\le\chi_N\le CN^2",
    r"d\nu_w^o=W_o\,d\phi/F_o",
    r"M_w/\sqrt V",
    r"u_2",
]
count = 0
for expression in expressions:
    before = "(" + expression + ")"
    assert before in body, f"Expected exact editorial text absent: {expression!r}"
    count += body.count(before)
    body = body.replace(before, "$" + expression + "$")
assert r"(F_o\)" in body
body = body.replace(r"(F_o\)", "$F_o$")
assert "\u200b" in body
body = body.replace("\u200b", "")
path.write_text(body)
print(f"Open preparation only: {count} inline delimiters, one F_o delimiter, and one zero-width character repaired.")
