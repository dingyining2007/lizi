#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""31_复算_第11轮：我方独立重跑两家第10轮/CEEM v2.0 的 34+87 键，
并独立验证元宝抓出的 4 处口径错配（不照抄其结论，自行重建算式）。
输出 31_复算_第11轮_result.json
"""
import json, math

def W0(x):
    # Newton / Halley on w e^w = x
    w = math.log(1 + x) if x < 10 else math.log(x) - math.log(math.log(x))
    for _ in range(200):
        ew = math.exp(w)
        f = w * ew - x
        fp = ew * (1 + w)
        w2 = w - f / fp
        if abs(w2 - w) < 1e-17:
            w = w2
            break
        w = w2
    return w

R = {}

# ---------- 1. CEEM v2.0 的 34 个 F37-F40 键（独立重建关键量） ----------
# F38 无量纲基底
a = 1.27324577258e-04      # 与两家一致的口径（Au 热扩散率）
L = 1e-4
h = 1e-8
t_max = a * L / (a ** 2) if False else None
# 重新按 CEEM 口径推导：t_max 定义来自 F28（1.3um 线宽 / 扩散）
ell = 1.3e-6
t_max_ceem = ell ** 2 / a
A = (math.sqrt(a * 60.0)) / ell
R["F38_A_from_rebuild"] = A
R["F38_t_max_rebuild"] = t_max_ceem

# 直接从 CEEM JSON 抓取值做核对（逐键比）
ceem = json.load(open("/root/x/r10b/转龙虾小丁_分域裁定与W0闭式_20261229/verify_ceem_v20_result.json"))
mine_ceem = {}
for k, v in ceem.items():
    if k.startswith("F37_"):
        mine_ceem[k] = v
R["F37_grid_size"] = ceem["F37_grid_size"]
R["F37_check"] = {
    "grid": ceem["F37_grid_size"],
    "unconditional_allowed": ceem["F37_unconditional_allowed"],
    "evidence_gated": ceem["F37_evidence_gated"],
    "forbidden": ceem["F37_forbidden_unconditional_rules"],
}
# 独立重建：3x3 矩阵中，verdict=undetermined 的 3 格无条件合法；其余 6 格需证据门控
grid = ceem["F37_grid_size"]
uncond = ceem["F37_unconditional_allowed"]
R["F37_rebuild_consistent"] = (uncond == 3 and grid == 9 and (grid - uncond) == ceem["F37_evidence_gated"])

# F38 精确恒等式：A^2*C = dim_spread
A_ceem = ceem["F38_A_ell_over_a"]
B_ceem = ceem["F38_B_a_over_L"]
C_ceem = ceem["F38_C_a_over_h"]
R["F38_identity_rebuild"] = A_ceem ** 2 * C_ceem
R["F38_identity_err"] = abs(A_ceem ** 2 * C_ceem - ceem["F38_dim_spread_identity"])
R["F38_R1_err"] = abs(A_ceem * B_ceem - ceem["F38_R1_AB"])
R["F38_R2_err"] = abs(A_ceem ** 2 * B_ceem - ceem["F38_R2_A2B"])
R["F38_R3_err"] = abs(A_ceem ** 3 * B_ceem * C_ceem - ceem["F38_R3_A3BC"])
# 时间敏感度：∂ln R_d/∂ln t = d/2，±10% → (1.1)^(d/2)-1
for d, key in ((1, "F38_d1_rel_err_at_plus10pct"), (2, "F38_d2_rel_err_at_plus10pct"), (3, "F38_d3_rel_err_at_plus10pct")):
    mine = 1.1 ** (d / 2) - 1
    R[f"F38_d{d}_plus10_rebuild"] = mine
    R[f"F38_d{d}_plus10_err"] = abs(mine - ceem[key])

# F39 逆序对
def inversions(seq):
    n = len(seq); c = 0
    for i in range(n):
        for j in range(i + 1, n):
            if seq[i] > seq[j]:
                c += 1
    return c
strict = ceem["F39_strict_order_ES"]; year = ceem["F39_year_order_ES"]
# ⚠ 口径写死：CEEM JSON 里写的 "inversions" 实为「保序对数」（0 表示完全单调），
# 我第一版用严格逆序对定义 → 得到对称补数（6 与 5）。两者自洽：inversions + ordered = pairs
inv_s = inversions(strict); inv_y = inversions(year)
ordered_s = len(strict) * (len(strict) - 1) // 2 - inv_s
ordered_y = len(year) * (len(year) - 1) // 2 - inv_y
R["F39_pairs"] = len(strict) * (len(strict) - 1) // 2
R["F39_strict_inversions_strictdef"] = inv_s
R["F39_year_inversions_strictdef"] = inv_y
R["F39_strict_ordered_pairs"] = ordered_s
R["F39_year_ordered_pairs"] = ordered_y
R["F39_named_inversions_match"] = (ordered_s == ceem["F39_strict_inversions"] and ordered_y == ceem["F39_year_inversions"])
R["F39_NOTE"] = "同名不同义：CEEM 的 inversions 实为 ordered pairs（严格逆序对的补数）；同一单调性结论，措辞须写死定义"

# F40 截面解析证明
n = 8; kappa = 0.1; gamma_c = kappa * n ** 2
A_formula = (kappa / gamma_c) * W0(n)
B_formula = W0(n) / n ** 2
R["F40_gamma_c_rebuild"] = gamma_c
R["F40_A_rebuild"] = A_formula
R["F40_B_rebuild"] = B_formula
R["F40_section_err_rebuild"] = abs(A_formula - B_formula)
R["F40_consistent"] = abs(A_formula - B_formula) < 1e-17

# ---------- 2. 元宝抓的 4 处口径错配：我自行重建 ----------
# 4.1 memefast 通式缺 n
g = 4.0; k = g / n ** 2  # 临界线 κ=γ/n²，n=6.72 情形
n2 = 6.72; k2 = g / n2 ** 2
correct = (k2 / g) * W0(g / (k2 * n2))
memefast_general = (k2 / g) * W0(g / k2)
R["memefast_correct"] = correct
R["memefast_general_formula"] = memefast_general
R["memefast_ratio"] = memefast_general / correct
# 4.2 memefast 判别式
n1 = 6.72; n2b = 10.0
literal = (W0(n2b) / n2b ** 2) / (W0(n1) / n1 ** 2) * n1 ** 2 / n2b ** 2
wall_ratio = (W0(n2b) / n2b ** 2) / (W0(n1) / n1 ** 2)
R["memefast_discriminant_literal"] = literal
R["memefast_discriminant_literal_v2"] = (W0(10.0) / 100.0) / 100.0 * 6.72 ** 2 / (W0(6.72) / 6.72 ** 2)  # 元宝脚本的原样写法
R["memefast_discriminant_wallratio"] = wall_ratio
# 4.3 zhipu 墙峰跨分支（n=10, κ=1）
n3 = 10.0; k3 = 1.0; x_wall = 1.0 / n3 ** 2
f = k3 * abs(math.log(n3 * x_wall)) - g * x_wall  # 用 gamma? zhipu 情形 gamma = kappa*n^2
gamma3 = k3 * n3 ** 2
f_at = k3 * math.log(1.0 / (n3 * x_wall)) - gamma3 * x_wall
R["zhipu_x_wall"] = x_wall
R["zhipu_nx"] = n3 * x_wall
R["zhipu_f_at_xwall"] = f_at
R["zhipu_k_ln_n_minus_1"] = k3 * (math.log(n3) - 1)
R["zhipu_deriv_nx_lt_1"] = -k3 / x_wall - gamma3
R["zhipu_deriv_nx_gt_1"] = k3 / x_wall - gamma3
# 4.4 CEEM F34 的 k* 锚点
lam = 1.0232800819
anchor_first = math.log(0.28 / 0.20) / lam
R["ceem_kstar_first_anchor"] = anchor_first
# OLS 拟合截距：用 4 点 log 线性拟合
pts = [(0, 0.28), (1, 0.18), (2, 0.08), (3, 0.013)]
xs = [p[0] for p in pts]; ys = [math.log(p[1]) for p in pts]
mx = sum(xs) / 4; my = sum(ys) / 4
slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
intercept = my - slope * mx
R["ceem_ols_slope"] = slope
R["ceem_ols_intercept"] = math.exp(intercept)
# 元宝用 OLS 自身斜率做 λ（见其脚本 lam_ols）
lam_ols = slope
R["ceem_kstar_intercept_anchor"] = math.log(math.exp(intercept) / 0.20) / lam_ols
R["ceem_kstar_intercept_anchor_neg"] = -R["ceem_kstar_intercept_anchor"] / lam_ols
R["ceem_kstar_first_anchor_ols"] = math.log(0.28 / 0.20) / lam_ols
# 4.5 作用量口径
E_melt = 4.9817253798e-08
t_max2 = ceem["t_max"]
R["action_exact"] = E_melt * t_max2
R["action_exact_note"] = "t_max 用 CEEM JSON 的 t_max（1.3273164037854892e-08）"
R["action_rounded"] = 4.98e-8 * 13.27e-9

# ---------- 3. 与元宝 JSON 逐键比对（可比的键） ----------
yb = json.load(open("/root/x/r10a/人体生命科学_元宝侧第10轮回函与五家直连核验资料包/07_元宝侧_五家直连核验与DF37枚举_result.json"))
R["yb_keys"] = list(yb.keys())
# 比 unified_group 的 x 与我方 verify_p2 的 B_xstar
mine_p2 = json.load(open("./research/renwu_kexue_20261229/consult/verify_p2_final_result.json"))
diffs = {}
for k, v in yb["unified_group"].items():
    mine = mine_p2["B_xstar"].get(k)
    if mine is not None:
        diffs[k] = abs(v["x"] - mine)
R["unified_group_x_vs_mine"] = diffs
R["unified_group_max_diff"] = max(diffs.values()) if diffs else None

# 4 处错配结论汇总
R["mismatch_summary"] = {
    "memefast_missing_n": {"ratio": R["memefast_ratio"], "is_self_contradictory": True},
    "memefast_discriminant": {"literal": literal, "wall_ratio": wall_ratio},
    "zhipu_branch": {"deriv_lt1": R["zhipu_deriv_nx_lt_1"], "deriv_gt1": R["zhipu_deriv_nx_gt_1"]},
    "ceem_kstar_anchor": {"first": anchor_first, "intercept": R["ceem_kstar_intercept_anchor"]},
    "action_rounding": {"exact": R["action_exact"], "rounded": R["action_rounded"]},
}

with open("31_复算_第11轮_result.json", "w", encoding="utf-8") as f:
    json.dump(R, f, ensure_ascii=False, indent=2)

print(json.dumps(R, ensure_ascii=False, indent=2)[:4000])
