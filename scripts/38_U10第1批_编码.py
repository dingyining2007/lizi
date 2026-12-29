#!/usr/bin/env python3
"""U10 第1批 A-01..A-08 我方八维编码（单方，不报 κ）。复跑即得 38 号表的汇总数字。"""
import json
DIMS=["样品防篡改","受试者受控","预设判定规则","第三方作弊顾问","伪迹控制","统计功效","盲法","独立重复"]
A={
 "A-01":"NA/NA/0/0/0/0/0/0","A-02":"NA/NA/0/0/0/0/0/0","A-03":"NA/NA/0/0/0/0/0/0","A-04":"NA/NA/0/0/0/0/0/0",
 "A-05":"NA/NA/0/0/0/0/0/0","A-06":"NA/NA/0/0/0/0/0/0","A-07":"NA/NA/0/0/0/0/0/0","A-08":"NA/NA/0/0/0/0/0/0",
}
SCOPE={"A-01":"narrative","A-02":"narrative","A-03":"narrative","A-04":"narrative","A-05":"narrative","A-06":"narrative",
 "A-07":"journal_issue","A-08":"journal_issue"}
rows={k:v.split('/') for k,v in A.items()}
summ={d:{"1":0,"0":0,"NA":0,"?":0} for d in DIMS}
for k,r in rows.items():
    for d,v in zip(DIMS,r): summ[d][v]+=1
out={"n_items":8,"n_dim":8,"n_cells":64,"encoding":A,"scope":SCOPE,
 "summary":summ,"is_empirical_all_false":all(SCOPE[k]!="empirical" for k in SCOPE),
 "kappa_reported":False,
 "kappa_blocked_reason":"无第二人编 A 批 → 无双编码；且 8/8 scope 非 empirical(6 narrative + 2 journal_issue) → 不该进 κ 分母",
 "proposed_gate":["is_empirical 先过，否则退组","分母只含 is_empirical=是 且双方都非 NA/?","同时报 ? 率与 NA 率，? 率>50% 标证据不足","κ≥0.7 只在 n 达预注册最小样本后判"]}
json.dump(out,open("38_U10第1批_编码_result.json","w"),ensure_ascii=False,indent=1)
print(json.dumps(out["summary"],ensure_ascii=False))
print("is_empirical_all_false =",out["is_empirical_all_false"],"| kappa_reported =",out["kappa_reported"])
