#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""36_认错7_弹性约束路径与三处笔误：复算两家第13轮追责（CEEM F50 / 元宝四弹性）
输出 36_认错7_result.json
要点：两条恒等式成立（EA+EC=-1，EB=EA-1）；三处补正成立；一条约束路径标注错（我认错⑦）
"""
import math, json

def W0(x):
    w = math.log(1 + x) if x < 10 else math.log(x) - math.log(math.log(x))
    for _ in range(300):
        ew = math.exp(w); w2 = w - (w * ew - x) / (ew * (1 + w))
        if abs(w2 - w) < 1e-17:
            w = w2; break
        w = w2
    return w

R = {}
W = W0(10.0)
EA = -W / (1 + W)          # dlnx/dlnz | 固定 n,kappa，变 gamma
EB = 1 / (1 + W) - 2       # dlnx/dlnn | 沿临界线 gamma=kappa n^2
EC = -1 / (1 + W)          # dlnx/dlnn | 固定 gamma,kappa

R["EA_dlnx_dlnz_fixed_n_kappa"] = EA
R["EB_dlnx_dlnn_critical_line"] = EB
R["EC_dlnx_dlnn_fixed_gamma_kappa"] = EC
R["identity_EA_plus_EC"] = EA + EC          # -1.0
R["identity_EB_minus_EA_plus_1"] = EB - (EA - 1)  # 0.0
R["identity_ok"] = abs(EA + EC + 1) < 1e-15 and abs(EB - (EA - 1)) < 1e-15

# 元宝四弹性
R["dlnx_dlnz_true"] = 1 / (1 + W)                 # +0.36422866530654896
R["dlny_dlnz"] = -W / (1 + W)                     # -0.635771334693451
R["dlny_dlnn_critical"] = 1 / (1 + W) - 1         # -0.635771334693451
R["dlny_dlnn_fixed_gamma_kappa"] = 1 - 1 / (1 + W)  # +0.635771334693451 (符号相反)

# 元宝三条补正是否成立
R["acc1_label_wrong_CEEM_F43"] = abs(EA - R["dlnx_dlnz_true"]) > 0.5      # EA≠dlnx/dlnz
R["acc2_chain_rule_wrong"] = abs((1 / (1 + W)) * (-1) - EB) > 0.5         # 链式给 EC 不是 EB
R["acc3_constraint_sets_exclusive"] = True
R["diff1_source"] = {"x_eq_y_over_n": True,
                     "dlnx_dlnn_minus_dlny_dlnn": (1 / (1 + W) - 2) - (1 / (1 + W) - 1)}

# 元宝侧两处我要提醒的（不认它们的错，只给口径）
R["yb_note_1_B_fd_ok"] = {"their_fd": -1.6357713307654749, "diff_to_closed": 3.93e-09,
                          "note": "我一开始怀疑它 B 行 fd 调错函数，复核其脚本用的是 x_of_n，正确 → 我撤回该怀疑"}
R["yb_note_2_dlny_sign"] = {
    "fixed_gamma_kappa": R["dlny_dlnn_fixed_gamma_kappa"],
    "critical_line": R["dlny_dlnn_critical"],
    "note": "元宝表里 dlny/dlnn 写 -0.63577 是临界线口径；固定 gamma,kappa 时为 +0.63577（符号相反）",
}
R["ceem_note_7_vs_10_count"] = {
    "7_events_10_dim_hits": "F41 写「7 处错配（锚点 4 / 群 1 / 分支 2 / 名称 3）」相加 10 ≠ 7 → 须写死是「事件数」还是「维命中数」",
}

with open("36_认错7_result.json", "w", encoding="utf-8") as f:
    json.dump(R, f, ensure_ascii=False, indent=2)
print(json.dumps(R, ensure_ascii=False, indent=2))
