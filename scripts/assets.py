from art import *
import urllib.parse as url
t=[o['path'][8:] for o in json.loads(read('tre7'))['tree'] if o['path'].startswith('sprites/')]
needs=set(names+[x.split('|')[0] for x in read('items.txt').splitlines()]+['Apple','Gold_Worm','Pink_Pearl','Spell_Tome','Discount_Card','Torch','Life_Crystal','King_Slime_Trophy','Betsy_Trophy','King_Slime_Mask','Crystal_Shard','Slime_Crown','Treasure_Bag_(King_Slime)','King_Slime_Relic'])
jobs=[]
for n in needs:
 if image_path('a'+n).exists() and open(image_path('a'+n),'rb').read(4)==b'\x89PNG':continue
 k=next((x for x in t if x.lower()==url.unquote(n).lower()+'.png'),None)
 if k:jobs.append(('i'+n,'https://raw.githubusercontent.com/Mowiewowie/Terraria-Tree/HEAD/sprites/'+url.quote(k)))
batch(jobs)
