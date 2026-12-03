import os,json
import os,json
a=[(x,y) for x,y in zip(*json.load(open(os.environ.get('MAKEFUN_INPUT_DIR','/input')+'/'+os.listdir(os.environ.get('MAKEFUN_INPUT_DIR','/input'))[0])).values()) if y>.2]
s=[sorted(c)[len(a)//8] for c in zip(*[iter([y for x,y in a])]*(len(a)//4))]
l='insufficient_data' if a[-1][0]-a[0][0]<14 else 'no_change' if max(s)/s[0]<1.1 else 'spike_recovery' if s[-1]/max(s)<.8 else 'sustained_rise' if s[-1]/s[-2]>1.2 else 'step_stable'
json.dump(dict(label=l,onset_time=next((x for x,y in a[(s.index(max(s))*2+1)*len(a)//8::-1] if y<=s[0]*(max(s)/s[0])**.1),a[0][0]) if l[0]=='s' else None),open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+os.listdir(os.environ.get('MAKEFUN_INPUT_DIR','/input'))[0][:-3]+'.out','w'))
