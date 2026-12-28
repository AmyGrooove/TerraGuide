"""Read the Returnal recipes bundled in static/decomposition. Stop at vanilla items."""
import re
from roles import source_path,read,td,V,I,art,langs
from image_paths import image_url

vanilla={td[int(v['ID'])]:n for n,v in V.items() if v['ID'].isdigit() and int(v['ID']) in td}
def source(n):
 p=source_path('cl'+n+'.cs')
 if not p.exists():return ''
 return re.sub(r'//[^\n]*|/\*.*?\*/','',read('cl'+n+'.cs'),flags=re.S)
def groups():
 out={}
 for block in source('RecipeSystem').split('new RecipeGroup(')[1:]:
  name=re.search(r'RegisterGroup\("FargowiltasSouls:(\w+)"',block)
  if not name:continue
  rows=re.findall(r'ItemID\.(\w+)|ItemType<(\w+)>',block.split(';')[0])
  out[name[1]]=list(dict.fromkeys(('v:'+v if v else n) for v,n in rows))
 return out

def graph():
 g=groups()
 data={}
 def add(n):
  if n in data:return
  data[n]=[]
  if n.startswith('v:'):return
  s=source(n)
  if not s:return
  force=n.endswith('Force') or n=='TerrariaSoul'
  if force:
   base=list(dict.fromkeys(re.findall(r'ItemType<(\w+(?:Enchant|Force))>',s.split('AddRecipes()')[0])))
   assert base,n
   data[n]=[[([x],1) for x in base]]
   if n=='CosmoForce':data[n][0].append((['Eridanium'],5))
   if n=='TerrariaSoul':data[n][0].append((['AbomEnergy'],10))
  else:
   for block in re.findall(r'CreateRecipe\(\)(.*?)\.Register\(\)',s,re.S):
    block=re.sub(r'AddIngredient\(ModContent.ItemType<(\w+)>\(\)\)',r'AddIngredient<\1>()',block)
    parts=[]
    for mod,van,grp,q in re.findall(r'(?:AddIngredient<(\w+)>\(|AddIngredient\(ItemID\.(\w+)\s*,?\s*|AddRecipeGroup\("FargowiltasSouls:(\w+)"\s*,?\s*)(\d*)\)',block):
     ids=g[grp] if grp else [mod or 'v:'+van]
     assert ids,(n,grp)
     parts.append((ids,int(q or 1)))
    if parts:
     assert len(parts)==block.count('AddIngredient')+block.count('AddRecipeGroup'),(n,block[:600])
     data[n].append(parts)
  for recipe in data[n]:
   for ids,q in recipe:
    for x in ids:add(x)
 add('EternitySoul')
 return data


def tracker(ident):
 raw=graph()
 def key(n):
  if n.startswith('v:'):return ident(vanilla[n[2:]])
  if n in ('Eridanium','AbomEnergy'):return dict(Eridanium='erid',AbomEnergy='energy')[n]
  return ident(n)
 ids={n:key(n) for n in raw}
 recipes={};stations={}
 labels=dict(CrucibleCosmosSheet='Тигель космоса',LuminiteOmniforgeTile='Люминитовая кузница',EnchantedTreeSheet='Зачарованное дерево',TinkerersWorkbench='Мастерская инженера',MythrilAnvil='Мифриловая или орихалковая наковальня',LunarCraftingStation='Древний манипулятор',DemonAltar='Алтарь демонов или Багрянца',Anvils='Железная или свинцовая наковальня',WorkBenches='Верстак',Loom='Ткацкий станок')
 for n,opts in raw.items():
  if not opts:continue
  k=ids[n]
  recipes[k]=[[dict(ids=list(dict.fromkeys(ids[x] for x in group)),n=q) for group,q in rows] for rows in opts]
  station=re.findall(r'AddTile(?:<|\(TileID\.)(\w+)',source(n))
  stations[k]=labels[station[0]] if station else 'Вручную'
 return dict(recipes=recipes,stations=stations,ids=list(dict.fromkeys(ids.values())),
             enchants=[k for n,k in ids.items() if n.endswith('Enchant')])

