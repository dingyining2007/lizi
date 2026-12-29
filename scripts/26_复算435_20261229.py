"""小丁独立复算 236→239→271→310→348→383→401→435（2026-12-29）"""
import csv,glob,re,json,os
B='./research/renwu_kexue_20261229/'
X='/root/x/'
def md(p): return set(u.rstrip('.,;)】') for u in re.findall(r'https?://[^\s\)\]\uff0c\u3002\uff1b,;"\'>]+',open(p,encoding='utf-8',errors='ignore').read()))
def csvu(p,col='完整URL'):
    rows=list(csv.DictReader(open(p,encoding='utf-8-sig')))
    if col not in rows[0]:
        for k in rows[0]:
            if 'URL' in k.upper(): col=k;break
    return set(r[col].strip() for r in rows if r.get(col))
def g(pat): return glob.glob(pat)[0]
R={}
v=md(B+'00_资料汇编_全网网址.md')|md(g(B+'incoming_1017/A/*/07_全网网址汇编.md'))
v|=csvu(g(B+'incoming_1036/A_yuanbao/*/附录B_V3资料包/来源网址清单_40条.csv'),'URL')
v|=md(g(B+'incoming_1017/B/*/附录A_前期资料网址汇编_V0基础.md'))
R['v1']=len(v)
v|=csvu(g(B+'incoming_1102/A_yuanbao2/*/04_替代源追加清单.csv'),'URL'); R['v2']=len(v)
f=csvu(g(B+'incoming_1117/A_yb3/*/04_前沿网址追加清单.csv')); R['f31']=len(f); R['f31_new']=len(f-v); v|=f; R['v3_csv_only']=len(v)
R['v3_with_nature_entry']=len(v)+1
for tag,pat in [('v4',X+'r4a/*/04_新增网址清单_v4.csv'),('v5',X+'r5a/*/05_新增网址清单_v5.csv'),('v6',X+'r6a/*/04_新增网址清单_v6.csv'),('v7',X+'r7a/*/04_新增网址清单_v7.csv'),('v8',X+'r8/yb/*/04_新增网址清单_v8.csv')]:
    s=csvu(g(pat)); R[tag+'_batch']=len(s); R[tag+'_new']=len(s-v); v|=s; R[tag]=len(v)
R['final_csv_only']=len(v)
R['final_with_nature_entry']=len(v)+1
R['delta_every_round']=1
print(json.dumps(R,indent=2))
