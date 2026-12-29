"""G10：F28 q_min 分母口径四选（小丁 2026-12-29）"""
import json
P=3.75323123076923; SOL=62938592.46828887
R={}
areas={'top':1.3e-10,'side':1.0e-11,'all':2.8026e-10,'veq':5.52877481367888e-12}
for n,A in areas.items():
    R[f'q_{n}']={'area':A,'q':P/A,'over_solar':P/A/SOL}
R['area_spread_ratio']=max(areas.values())/min(areas.values())
R['CEEM_uses']='top (a*L) ; verified P/q=1.3e-10'
print(json.dumps(R,indent=2,ensure_ascii=False))
