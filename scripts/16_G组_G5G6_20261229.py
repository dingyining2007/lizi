"""G5/G6 小丁增益（2026-12-29）
G5 精气神三层 τ 估计量必须先定义（AR1 lambda 或 1/e 交叉，二选一）
G6 1-NN 正确率下界 Acc >= 1 - d_w/d_b ，反推 CEEM F18 判死阈值 2.0 的解析来源
"""
import math, json
R={}
# G6 用 CEEM F18 的实测数
dw=0.072966; db=0.659630
R['G6_dw']=dw; R['G6_db']=db; R['G6_ratio']=db/dw
R['G6_acc_lower_bound']=1-dw/db
R['G6_ceem_LOO']=1.0
R['G6_lower_le_LOO']=R['G6_acc_lower_bound']<=R['G6_ceem_LOO']
# 反推：阈值 2.0 是否恰为 LOO下界=0.5 的点
R['G6_ratio_for_acc_05']=2.0
R['G6_acc_at_ratio_2']=1-1/2.0
R['G6_acc_at_ratio_9p04']=1-1/R['G6_ratio']
# 更一般: 若期望 1-NN 达到 0.75 需要多大的 ratio
R['G6_ratio_for_acc_075']=1/(1-0.75)
# 误判率上限
R['G6_err_upper']=dw/db
print(json.dumps(R,indent=2,ensure_ascii=False))
