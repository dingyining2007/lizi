"""G11：psi 效应量收缩链的一阶衰减斜率（小丁 2026-12-29）"""
import math,json
es=[0.28,0.18,0.08,0.013]
R={}
for i,v in enumerate(es):
    R[f'ES_stage{i}']={'es':v,'ratio_to_first':v/es[0],'cum_decay':es[0]/v}
lam=-math.log(es[-1]/es[0])/3
R['lambda_per_stage']=lam
R['half_life_stages']=math.log(2)/lam
R['decay_total']=es[0]/es[-1]
R['note']='ES0=Honorton1985 0.28; ES1=HarrisRosenthal1988 0.18; ES2=TressoldiStorm2024 0.08; ES3=MiltonWiseman1999 0.013'
print(json.dumps(R,indent=2,ensure_ascii=False))
