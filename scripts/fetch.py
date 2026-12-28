from pathlib import Path
from image_paths import image_path, IMAGES
import re,subprocess,concurrent.futures as cf,html,json,os
ROOT = Path(__file__).resolve().parents[1]
STATIC = ROOT / 'static'
DECOMPOSITION = STATIC / 'decomposition'
LOADERS = ['advfetch', 'art', 'assets', 'fetch', 'image_paths', 'last', 'more', 'pull', 'second', 'slow', 'steam', 'util', 'verify']
MOD_FILES = {'ai.json','tree','alctree','mtree','qtree','alcmain','alcworld','setsbonus','clbalance','build.txt','pbuild.txt'}

def source_path(name):
 name=os.fspath(name)
 if os.path.dirname(name):
  raise ValueError('Expected a file name: '+name)
 if name in MOD_FILES or name.endswith(('.cs','.csproj','.hjson')) or re.fullmatch(r'(?:build|src)[0-9]+',name):
  return DECOMPOSITION/name
 if name in ('terraria-guide-base.html','terraria-guide-classes.html'):
  return ROOT/name
 if name.endswith('.py'):
  return (ROOT/'scripts' if name[:-3] in LOADERS else STATIC/'build')/name
 if name in ('ui.html','app.js','collection.js','panel.js','role.css'):
  return STATIC/'templates'/name
 if name.endswith('.txt'):
  return STATIC/'data'/'guide'/name
 if name.endswith('.json') or name=='tditems':
  return STATIC/'data'/'terraria'/name
 if re.fullmatch(r'(?:m|c|log|last)[0-9]+',name) or name in ('collection','steamtest','changelogtest'):
  provider='steam'
 elif name.startswith(('git','rel','tre','repo')) or name in ('qch','icons','maprepo','modrelease','terrdata'):
  provider='github'
 else:
  provider='wiki'
 return STATIC/'cache'/provider/name

def read(n):return open(source_path(n),encoding='utf8').read()
mods=[(x,html.unescape(y)) for x,y in re.findall('id=(\\d+).{0,40}workshopItemTitle..([^<]+)',read('collection'))]
def fetch(p):
 n,u=p
 dest=image_path(n)
 if dest.is_file() or n.lower().endswith(('.png','.gif')) or u.lower().split('?')[0].endswith(('.png','.gif')):
  IMAGES.mkdir(parents=True,exist_ok=True)
  n=str(dest)
 else:
  n=source_path(n)
  n.parent.mkdir(parents=True,exist_ok=True)
 if not os.path.exists(n) or os.stat(n).st_size<100:
  subprocess.run(['curl.exe','-Ls','--max-time','35','--retry','1',u,'-o',n])
def batch(l):
 with cf.ThreadPoolExecutor(7) as e:list(e.map(fetch,l))
if __name__=='__main__':
 batch([('m'+x,'https://steamcommunity.com/sharedfiles/filedetails/?id='+x) for x,y in sorted(mods,key=lambda t:'Fargo' not in t[1] and t[1]!='Split')]+[('tree','https://api.github.com/repos/Fargowilta/FargowiltasSouls/git/trees/master?recursive=1'),('wiki','https://terraria.wiki.gg/wiki/Modifiers'),('test.png','https://terraria.wiki.gg/images/Map_Icon_King_Slime.png'),('icons','https://api.github.com/repos/TEdit/Terraria-Map-Editor/git/trees/main?recursive=1')])
