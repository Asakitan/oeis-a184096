# 周期离散波动方程：有限高度解的精确计数

Chain.Ren · 独立研究 · 2026-11-27

速度一的离散波在时空环面上分解为两个方向的行波。两个周期的最大公因数决定有一个或两个独立的奇偶块；对每块消去常数平移自由度，得到适用于任意正整数周期与任意高度数的解数公式。这给出 [A184096](https://oeis.org/A184096) 所猜的有理生成函数。

[完整证明](PROOF.md) · [复核脚本](verify.py) · [文献核对](PRIOR.md) · [公开版本](https://github.com/Asakitan/oeis-a184096/releases/tag/proof-v1.0.1) · [引用](CITATION.cff)

运行 `python -B verify.py` 独立枚举全部初始时间层并核对多个时空周期、字母表与分式。
