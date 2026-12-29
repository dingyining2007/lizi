"""G 组 · 小丁形式增益三则（2026-12-29）

G1 饱和臂反例：对 EI(ε) 满足 EI(0)=ln N，饱和臂 EI=(1−ε)ln N 在 ε 翻倍时贡献比 =1.000…，
   若要"斜率为2"的法则即高估，需二阶项支撑（给 1+O(ε²) 的反例）。
G2 局部有效信息交叉比 E_eff = κ(0) − κ(0.5)（κ=ln N − EI），把 N 与 ε 变化解耦。
G3 选择性压缩比 S = 2^{1−k}（二值），S₃ = 3^{1−k}（三值）。

复现：python3 13_G组_我方三则形式增益.py
"""
import math, json

R = {}

def EI_sat(N, eps):
    return (1.0 - eps) * math.log(N)

for eps in (0.0, 0.01, 0.02, 0.1, 0.2):
    R[f'G1_EI_N8_eps{eps}'] = EI_sat(8, eps)

R['G1_ratio_001_to_002'] = (EI_sat(8, 0.01) - EI_sat(8, 0.02)) / (EI_sat(8, 0.0) - EI_sat(8, 0.01))
R['G1_ratio_01_to_02']   = (EI_sat(8, 0.1)  - EI_sat(8, 0.2))  / (EI_sat(8, 0.0) - EI_sat(8, 0.1))
R['G1_naive_expected_doubling_ratio'] = 2.0
R['G1_actual_saturated_ratio'] = 1.0
R['G1_slope_dEI_deps'] = -math.log(8)
R['G1_slope_over_EI0'] = -1.0

# 二阶项：若想区分"真信息"，须有 |ratio - 1| 可观测偏差
def EI_quad(N, eps, b):
    return (1.0 - eps) * math.log(N) - b * eps * eps

R['G1_quad_ratio_001_b001'] = (EI_quad(8, 0.01, 0.01) - EI_quad(8, 0.02, 0.01)) / (EI_quad(8, 0.0, 0.01) - EI_quad(8, 0.01, 0.01))
R['G1_deviation_from_1'] = abs(R['G1_quad_ratio_001_b001'] - 1.0)

# G2
def EI_two_layer(eps, lam=2.3, b=0.12):
    return 1.0 + math.exp(-lam * eps) * b

E0 = EI_two_layer(0.0); E5 = EI_two_layer(0.5)
R['G2_EI_layer_eps0'] = E0
R['G2_EI_layer_eps05'] = E5
R['G2_Eeff_lnN8'] = (math.log(8) - E0) - (math.log(8) - E5)
R['G2_Eeff_over_EI0'] = abs(R['G2_Eeff_lnN8']) / E0

# G3
for k in (1, 2, 3, 4):
    R[f'G3_S_bin_k{k}'] = 2.0 ** (1 - k)
R['G3_S_bin_k1_over_k3'] = 4.0
for k in (1, 2, 3):
    R[f'G3_S_trit_k{k}'] = 3.0 ** (1 - k)
R['G3_S_trit_k1_over_k3'] = 9.0

print(json.dumps(R, indent=2, ensure_ascii=False))
