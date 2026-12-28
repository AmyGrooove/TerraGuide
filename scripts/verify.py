import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'static/build'))
from gen import *
import time
for d in ['terraria','fargosmods','splitmod']:
 links=[a['url'] for a in list(I.values())+list(B.values())]+list(D['sources'].values())
 titles=sorted(set(u.split('/wiki/')[-1] for u in links if u.startswith('https://'+d+'.wiki.gg/wiki/')))
 for i in range(0,len(titles),45):
  k='api'+d+str(i)
  fetch((k,'https://'+d+'.wiki.gg/api.php?action=query&titles='+url.quote('|'.join(titles[i:i+45]))+'&format=json&redirects=1'))
  time.sleep(6)
