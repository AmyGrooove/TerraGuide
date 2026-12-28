import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'scripts'))
from util import *
from image_paths import image_path, image_url
import urllib.parse as url
D=dict(pack='3793569180',date='27.12.2026',mods=[],stages={},bosses={},items={},recipes={},stations=dict(hand='Вручную',altar='Демонический или багровый алтарь',anvil='Железная или свинцовая наковальня',forge='Печь',glass='Бутылка на столе',work='Верстак',myth='Мифриловая или орихалковая наковальня',ancient='Древний манипулятор',omni='Люминитовая кузница',hell='Адская печь',loom='Ткацкий станок',shimmer='Мерцало'),perks={},prefixes={},art={},builds={},gates={},buffs='Campfire Heart_Lantern Star_in_a_Bottle Bast_Statue Sharpening_Station Ammo_Box Crystal_Ball Bewitching_Table War_Table'.split())
art_by_content = {}
def art(k,*paths):
 for name in paths:
  p=image_path(name)
  if not p or not p.is_file():continue
  b=p.read_bytes()
  if b[:4] not in [b'\x89PNG',b'GIF8']:continue
  if b in art_by_content:return art_by_content[b]
  art_by_content[b]=k
  D['art'][k]=image_url(name)
  return k
 print('нет изображения',k);return ''
def loc(k,typ='Items'):
 s=read('ru-RUMods.FargowiltasSouls.'+typ+'.hjson')
 m=re.search(r'^'+k+r': \{\s*DisplayName: ([^\n]+)',s,re.M)
 return m[1].strip('"') if m and not m[1].startswith('"{$') else ''
def rows(n):
 for l in read(n+'.txt').strip().splitlines():yield l.split('|')
V='Terraria';F='Returnal';S='Split'
def wiki(mod,en):return 'https://'+{V:'terraria',F:'fargosmods',S:'splitmod'}[mod]+'.wiki.gg/wiki/'+en.replace(' ','_')
for l in rows('items'):
 k,ru,src,en,asset=(l+['',''])[:5]
 mod=F if asset else S if en else V
 en=en or url.unquote(k).replace('_',' ')
 translated=loc(asset) if asset else ''
 D['items'][k]=dict(ru=translated or ru,en=en,mod=mod,src=src,icon=art(k,asset+'.png','a'+k,'i'+k,'s'+k),url=wiki(mod,en),type='Материал',local=bool(translated))
I=D['items']
for l in rows('boost'):
 k,ru,src,fx,cap,gate,slot,en=(l+['']*4)[:8]
 mod=S if k=='overload' else F if en else V
 en=en or url.unquote(k).replace('_',' ')
 translated=loc(k) if mod==F else ''
 I[k]=dict(ru=translated or ru,en=en,mod=mod,src=src,fx=fx,type='Постоянный эффект',icon=art(k,k+'.png','a'+k,'i'+k,'s'+k),url=wiki(mod,en),local=bool(translated))
 D['perks'][k]=dict(cap=int(cap or 1),gate=gate,slot=slot)
for k in D['buffs']:I[k]['type']='Станция усиления'
def rec(k,st,parts,num=1):
 a=D['recipes'].setdefault(k,[])
 parts={t.split(':')[0]:int((t.split(':')+['1'])[1]) for t in parts.split()}
 assert all(i in I for i in parts),(k,parts)
 a.append(dict(id=k+'-'+ '-'.join(parts),station=st,parts=parts,out=num))
for m in ['Gold','Platinum']:
 rec('Slime_Crown','altar',m+'_Crown Gel:20')
 rec(m+'_Crown','anvil',m+'_Bar:5 Ruby')
 rec('effigy','myth',m+'_Bar:4 Pixie_Dust:2 Soul_of_Light:2 Crystal_Shard:3')
 for evil in ['Rotten_Chunk','Vertebra']:rec('deviCurse','altar','Pink_Gel '+m+'_Ore '+evil+' Stinger Chum_Bucket')
for m in ['Gold','Platinum','Iron','Lead','Demonite','Crimtane','Mythril','Orichalcum']:
 rec(m+'_Bar','forge',m+'_Ore:'+('4' if m in ['Gold','Platinum','Mythril'] else '5' if m=='Orichalcum' else '3'))
for m in ['Demonite','Crimtane']:
 rec('Deer_Thing','altar','Flinx_Fur:3 Lens '+m+'_Ore:5')
 rec('urn','altar','Clay_Block:100 Sturdy_Fossil:25 Topaz:10 '+m+'_Bar:10')
for m in ['Iron','Lead']:
 for evil in ['Rotten_Chunk','Vertebra']:rec('Mechanical_Worm','myth',evil+':6 '+m+'_Bar:5 Soul_of_Night:6')
 rec('Mechanical_Eye','myth','Lens:3 '+m+'_Bar:5 Soul_of_Light:6')
 rec('Mechanical_Skull','myth','Bone:30 '+m+'_Bar:5 Soul_of_Light:3 Soul_of_Night:3')
 rec('sigil','ancient','Acorn:5 '+m+'_Bar:5 Hellstone_Bar:5 Frost_Core:2 Soul_of_Light:5 Soul_of_Night:5 Forbidden_Fragment:2 Coral:5 Luminite_Bar:5')
for m in ['Mythril','Orichalcum']:rec('lure','myth',m+'_Bar:4 Enchanted_Nightcrawler:3 Soul_of_Flight:5 Armored_Cavefish')
for m in ['Vile','Vicious']:rec(m+'_Powder','glass',m+'_Mushroom',5)
rec('Bottle','forge','Glass',2)
for l in """Slime_Crown
Suspicious_Looking_Eye altar Lens:6
Worm_Food altar Vile_Powder:30 Rotten_Chunk:15
Bloody_Spine altar Vicious_Powder:30 Vertebra:15
Abeemination hand Honey_Block:5 Stinger Hive:5 Bottled_Honey
Glass forge Sand_Block:2
Celestial_Sigil ancient Solar_Fragment:12 Vortex_Fragment:12 Nebula_Fragment:12 Stardust_Fragment:12
Mana_Crystal hand Fallen_Star:5
Vital_Crystal shimmer Life_Crystal
Arcane_Crystal shimmer Mana_Crystal
Aegis_Fruit shimmer Life_Fruit
Hellstone_Bar hell Hellstone:3 Obsidian
Luminite_Bar ancient Luminite:4
Enchanted_Nightcrawler hand Worm Fallen_Star
coat work plank:10 Squirrel
Goblin_Battle_Standard loom Tattered_Cloth:10 Wood:5
Pumpkin_Moon_Medallion myth Pumpkin:30 Ectoplasm:5 Hallowed_Bar:10
Naughty_Present myth Silk:20 Ectoplasm:5 Soul_of_Fright:5
Silk loom Cobweb:7
abomCurse omni Goblin_Battle_Standard Pirate_Map Pumpkin_Moon_Medallion Naughty_Present Snow_Globe Eternia_Crystal Luminite_Bar:5
mutCurse omni erid:5 energy:5 Luminite_Bar:15""".splitlines()[1:]:rec(*l.split(' ',2))
stages=['Начало пути','Первые испытания','До Скелетрона','Перед хардмодом','Ранний хардмод','Механизмы','После механизмов','После Плантеры','После Голема','Лунные события','Чемпионы','Финал Returnal']
for i,l in enumerate(rows('events')):D['stages']['s'+str(i)]=dict(name=stages[i],notes=l)
B=D['bosses']
for l in rows('boss'):
 step,k,ru,en,a,summon,spawn,fight,loot,gate=(l+[''])[:10]
 mod=F if not a.isdigit() else S if k in 'spirit shot menace paraffin mirage insurgent seth unchained'.split() else V
 if k=='betsy':mod=V
 if k=='menace':gate='brain/worm';spawn='После Мозга или Пожирателя миров ночью поговорите с Menacing Person на поверхности. Для повтора обратитесь к Funky Soul у астролога.'
 if k=='coffin':spawn='Найдите две проклятые урны в подземной пустыне. Правой кнопкой выпустите и победите обе блуждающие души. Войдите в особую комнату пирамиды. Повторный вызов через Cursed Artifact.';loot='Проклятый анх, одно из четырёх видов оружия'
 if k=='trojan':loot='Беличий крюк, коробка механизмов, оружие белок'
 if k=='deer':loot='Глазное яблоко Честера, оленье сухожилие'
 if k=='baron':loot='Ржавый кислородный баллон, два предмета из набора Барона'
 if k=='light':loot='Восстановитель жизни для установки точки возрождения без жилья'
 if k=='insurgent':loot='Элемент боли, части одержимых доспехов'
 if k=='golem':loot=loot.replace('Жук','Панцири жука')
 if k=='king':fight+=' После короткой остановки выпускает веер. Во второй фазе готовьтесь к серии малых прыжков.'
 if k=='mutant':fight+=' В Masochist увеличен минимум прямых выпадов копьём.'
 if k=='abom':fight+=' В Masochist приготовьтесь к усиленному ракетному залпу.'
 if k=='spirit':fight+=' Ножницы могут вдвое снизить защиту.'
 if k=='menace':fight+=' После диалога следите за грозовой тучей.'
 translated=loc(a,'NPCs') if mod==F else ''
 pageName='Seth' if k=='unchained' else en+(' (boss)' if k in ['devi','abom','mutant'] else '')
 icon=art('b'+k,a+'_Head_Boss.png','artpic'+str(int(a)+2) if a.isdigit() else '','pic'+str(int(a)+2) if a.isdigit() else '','a'+en.replace(' ','_'),'i'+en.replace(' ','_'),'b'+k,'iBetsy_Trophy' if k=='betsy' else '')
 hero=art('h'+k,a+'_Still.png') if image_path(a+'_Still.png').is_file() else icon
 if summon:I[summon]['type']='Призыв'
 B[k]=dict(stage='s'+step,ru=translated or ru,en=en,mod=mod,icon=icon,hero=hero,summon=summon,spawn=spawn,fight=fight,loot=loot,url=wiki(mod,pageName),local=bool(translated))
 D['gates'][k]=gate.split(',') if gate else []
D['order']='trojan king eye spirit coffin worm brain shot bee menace deer skeletron devi wall queen paraffin baron destroyer twins prime mirage light plant insurgent golem betsy duke empress seth unchained cult moon timber terra earth nature life death soul will cosmos abom mutant'.split()
for k in ['trojan','king','eye']:B[k]['stage']='s0'
B['coffin']['stage']='s1'
assert set(B)==set(D['order']) and len(B)==len(D['order'])
for k in D['order']:
 for gate in D['gates'][k]:assert all(x in D['order'][:D['order'].index(k)] for x in gate.split('/'))
exec(read('info.py'))
for section in ['items','bosses','recipes','prefixes','art']:print(section,len(D[section]))
if __name__=='__main__':
 sys.modules['gen']=sys.modules[__name__]
 from render_page import publish
 from variants import reference,ident
 D['guidebook']=reference(ident)
 publish(D,True)
