from util import read,source_path
from urllib.parse import quote
import json

def wiki(item):
 url=item.get('url','')
 if item['en']=='Soul of Eternity':return 'https://fargosmods.wiki.gg/wiki/Soul_of_Eternity'
 if item.get('mod')=='Returnal' and 'wiki.gg/' not in url:
  name=item['en']
  if name in ('Dynamite Squirrel Staff','Boreal Staff','Enchanted Lifeblade','Crystalline Congregation','Cosmic Core'):
   return 'https://fargosmods.wiki.gg/wiki/Special:Search?go=Go&search='+quote(name)
  return 'https://fargosmods.wiki.gg/wiki/'+quote(name.replace(' ','_'))
 if item['en']=='Overloading Crystal':
  return 'https://splitmod.wiki.gg/wiki/Mod_progression#:~:text=Overloading%20Crystal'
 if 'wiki.gg/' in url:return url
 return 'https://terraria.wiki.gg/wiki/Special:Search?search='+quote(item['en'])

def publish(data,template=False):
 order=data['order']
 if template:
  builds={}
  for k in order:
   n=data['bosses'][k].get('summon')
   builds[k]={'summon':[{'label':'Призыв','items':[dict(id=n,n=2 if k=='coffin' else 1)]}]} if n else {}
  classes={'universal':dict(name='Основа',builds=builds)}
 else:classes=data['classes']
 bosses={k:{f:v[f] for f in ('icon','hero','ru','en','url','stage')} for k,v in data['bosses'].items() if k in order}
 icons={data['items']['sigil']['icon']}|{b[x] for b in bosses.values() for x in ('hero','icon')}
 tracker=data.get('tracker',{})
 ids=set(data['perks'])|set(tracker.get('ids',[]))
 links=data.get('linked',{})
 guide=data.get('guidebook',[])
 for part in guide:
  ids.update(x['id'] for x in part['entries'])
 for role,c in classes.items():
  if 'icon' in c:icons.add(c['icon'])
  assert list(c['builds'])==(order if template else order+['final'])
  for k,b in c['builds'].items():
   for opts in list(b.values())+[opts for change in links.get(role,{}).get(k,[]) for opts in change.values()]:
    assert 1<=len(opts)<=3
    for opt in opts:
     for x in opt['items']:
      ids.add(x['id'])
 items={}
 for key in sorted(ids):
  a=data['items'][key]
  items[key]=dict(mod=a['mod'],ru=a['ru'],en=a['en'],icon=a['icon'],url=wiki(a))
  icons.add(a['icon'])
 db=dict(tracker=tracker,guide=guide,linked=links,template=template,pack=data['pack'],order=order,classes=classes,bosses=bosses,
  stages={k:{'name':v['name']} for k,v in data['stages'].items()},items=items,
  perks={k:{'cap':v['cap']} for k,v in data['perks'].items()},
  prefixes=data['prefixes'],
  art={k:data['art'][k] for k in sorted(icons) if k},logo=data['items']['sigil']['icon'])
 # tModLoader ru_RU, Fargo's Souls 2.0.0.15 and Split 1.0.12.
 names=json.loads(read('guide-names.ru.json'))
 labels={}
 for section in ('items','bosses','prefixes'):
  for key,(english,russian) in names[section].items():
   entry=db[section].get(key)
   if not entry:continue
   if section=='prefixes':
    if entry[1]==english:entry[0]=russian
   elif entry['en']==english:
    if section=='items':labels[entry['ru']]=russian
    entry['ru']=russian
 for role in classes.values():
  for build in role['builds'].values():
   for option in build.get('weapon',[]):
    option['label']=labels.get(option['label'],option['label'])
 html=read('ui.html').lstrip('\ufeff').replace('/*STYLE*/',read('role.css').lstrip('\ufeff')).replace('/*LOGIC*/',read('app.js')+'\n'+read('collection.js')+'\n'+read('panel.js').lstrip('\ufeff')).replace('/*DATA*/',json.dumps(db,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
 dest=source_path('terraria-guide-base.html' if template else 'index.html')
 dest.write_text(html,encoding='utf8')
 print(dest.name,len(classes)*len(order),len(items))

