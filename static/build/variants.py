from roles import *
from fieldguide import provisions,reference
from eternity import tracker
from image_paths import image_url

index={v['en']:i for i,v in I.items()}
def ident(n):
 if n in I:return n
 if n in index:return index[n]
 if n in V:
  v=V[n];i='v'+v['ID']
  I[i]=dict(en=n,ru=RU[td[int(v['ID'])]],mod='Terraria',url=v['WikiUrl'],icon=i)
 else:
  i=n
  ru,en=[re.search('^'+n+r': \{\s*DisplayName: (.+)',s,re.M)[1].strip().strip('"') for s in langs]
  I[i]=dict(en=en,ru=ru,mod='Returnal',icon=i)
 art[i]=image_url(pic(n))
 index[n]=i
 return i

def row(n,p='',count=1):
 return dict(id=ident(n),prefix=p,n=count)
def option(label,items,**kwargs):return dict(label=label,items=items,**kwargs)
def selected_weapons():
 result={}
 for line in read('choices.txt').strip('\ufeff\n').splitlines():
  k,*groups=line.split('|')
  assert len(groups)==5
  result[k]=[g.split(';') for g in groups]
 assert list(result)==O
 return result
choices=selected_weapons()
bows={'MoonBow','Blood Rain Bow','Gold Bow','Platinum Bow','Demon Bow','Tendon Bow','Molten Fury',"The Bee's Knees",'Hellwing Bow','Daedalus Stormbow','Shadowflame Bow','Chlorophyte Shotbow','Tsunami','Eventide','Phantasm'}
def ammunition(n,i,k):
 if n in bows:
  if n in ('MoonBow',"The Bee's Knees",'Hellwing Bow','Eventide','Shadowflame Bow'):return 'Wooden Arrow'
  if k in ('worm','brain'):return "Jester's Arrow"
  if i<14:return 'Frostburn Arrow'
  if i<23:return 'Ichor Arrow' if k=='plant' else 'Holy Arrow'
  return 'Holy Arrow' if k in ('betsy','empress') else 'Venom Arrow'
 if n in ('Star Cannon','Super Star Shooter'):return 'Fallen Star'
 if n in ('Dart Rifle','TheBigSting'):return 'Crystal Dart'
 if n=='AcornCannon':return 'Acorn'
 if n=='Beenade':return ''
 if n=='FishStick':return ''
 if n=='DragonsDemise':return 'Gel'
 if n in ('Celebration Mk2','EaterLauncher','NukeFishron'):return 'Rocket III'
 if n=='Lightslinger':return 'Musket Ball'
 if i<14:return 'Musket Ball' if i<7 else 'Meteor Shot'
 if i<23:return 'Crystal Bullet'
 if k=='cult':return 'Musket Ball'
 return 'Luminite Bullet' if i>=32 else 'Chlorophyte Bullet'
def weapons(c,i,k):
 opts=[]
 for n in choices[k][c]:
  p='1-Demonic'
  if c==0 and n in ['Enchanted Sword','Starfury','Ice Blade','Blade of Grass','Volcano','Bee Keeper',"Night's Edge",'Death Sickle',"True Night's Edge",'Chlorophyte Saber','Terra Blade','Influx Waver','Star Wrath','Meowmere']:p='3-Legendary'
  if c==1:
   if n=='Beenade':p=''
   elif n not in ['Platinum Bow','Gold Bow','Minishark','Star Cannon','AcornCannon','Lightslinger','Chain Gun','Celebration Mk2']:p='4-Unreal'
  if c==2 and n in ['Diamond Staff','Ruby Staff','Amethyst Staff','Sky Fracture','Crystal Vile Shard','Rainbow Gun','Razorpine','Laser Machinegun','Nebula Blaze','Demon Scythe','Crystal Serpent','Meteor Staff','Rainbow Rod','Inferno Fork','Spectre Staff','Razorblade Typhoon','Flamelash','Blizzard Staff','Nebula Arcanum','Lunar Flare','Water Bolt','Nightglow','Spirit Flame']:p='5-Mythical'
  if n=='Chain Gun':p='4-Rapid'
  if c==3:p='1-Ruthless' if n!='Blade Staff' else '1-Demonic'
  if c==4:p='3-Legendary2' if n=='Terrarian' else '1-Godly'
  parts=[row(n,p,200 if n=='Beenade' else 1)]
  if c==1:
   ammo=ammunition(n,i,k)
   if ammo:parts.append(row(ammo,'',40 if ammo=='Acorn' else 500 if ammo=='Rocket III' else 600 if i<14 else 1200 if i<31 else 2000))
  if c==3:
   whip='Snapthorn' if i<12 else 'Spinal Tap' if i<14 else 'Kaleidoscope' if i>=28 else 'Dark Harvest' if i>=25 else 'Morning Star' if i>=23 else 'Durendal' if i>=18 else 'Cool Whip'
   if n in ['Sanguine Staff','Desert Tiger Staff','Abigail\'s Flower'] and 14<=i<25:whip='Firecracker'
   if 18<=i<25 and n in ('Blade Staff','Optic Staff','KamikazePixieStaff','Raven Staff'):whip='ElectricWhip'
   if n in ('Stardust Dragon Staff','BigBrainBuster'):whip='Firecracker'
   if i==42:whip='TheDestroyer'
   parts.append(row(whip,'3-Legendary'))
  opts.append(option(I[ident(n)]['ru'],parts))
 return opts

armor.update(flinx='Ancient Shadow Helmet,Flinx Fur Coat,Ancient Shadow Greaves',ancient='Ancient Shadow Helmet,Ancient Shadow Scalemail,Ancient Shadow Greaves',platinum='Platinum Helmet,Platinum Chainmail,Platinum Greaves',obs='Obsidian Outlaw Hat,Obsidian Longcoat,Obsidian Pants',tiki='Tiki Mask,Tiki Shirt,Tiki Pants',scale='Beetle Helmet,Beetle Scale Mail,Beetle Leggings',hood='Spectre Hood,Spectre Robe,Spectre Pants',rocket='Shroomite Helmet,Shroomite Breastplate,Shroomite Leggings',cosmic='EridanusHat,EridanusBattleplate,EridanusLegwear')
for c,name in enumerate(['Mask','Helmet','Headgear']):
 armor['ti'+str(c)]='Titanium '+name+',Titanium Breastplate,Titanium Leggings'
 armor['chl'+str(c)]='Chlorophyte '+name+',Chlorophyte Plate Mail,Chlorophyte Greaves'
labels=dict(ancient='Древняя теневая',gold='Золотая',platinum='Платиновая',jungle='Джунгли',flinx='Шуба флинкса',fossil='Ископаемая',molten='Расплавленная',meteor='Метеоритная',bee='Пчелиная',necro='Некроброня',frost='Морозная',spider='Паучья',adam='Адамантитовая',turtle='Черепашья',beetle='Жук · защита',scale='Жук · урон',bow='Грибнит · стрелы',gun='Грибнит · пули',rocket='Грибнит · ракеты',spectre='Спектр · урон',hood='Спектр · лечение',spooky='Жуткая',solar='Солнечная',vortex='Вихревая',nebula='Туманность',star='Звёздная',styx='Стикс',obs='Обсидиановая',tiki='Тики',cosmic='Космическая')
def suits_for(c,i,k,n):
 c=0 if c==4 else c
 if i<7:codes=[['ancient','platinum'],['fossil'],['jungle'],['flinx']][c]
 elif i<14:
  codes=[['molten'],['necro' if i>=12 else 'fossil'],['meteor','jungle'] if n=='Space Gun' else ['jungle'],['bee','obs'] if i>=9 else ['obs']][c]
 elif 18<=i<20:codes=[['h0','frost'],['h1','frost'],['h2','adam'],['h3','spider']][c]
 elif i<20:codes=[['frost','ti0'],['frost','ti1'],['adam','ti2'],['spider']][c]
 elif i<23:codes=[['h0','turtle'],['h1','chl1'],['h2','chl2'],['h3','spider']][c]
 elif i<32:
  codes=[['turtle','h0'] if i<25 else ['beetle','scale'],['bow' if n in bows else 'gun','h1'],['spectre','hood' if i!=31 else 'h2'],['spooky','tiki']][c]
 else:
  codes=[['solar','vortex','nebula','star'][c]]
  if i==41:codes.insert(0,'cosmic')
  if i==42:codes=['styx']
 # Rank by the selected weapon and how much uninterrupted contact this fight permits.
 if c==0 and 20<=i<23 and k=='plant':codes=['turtle','h0']
 if c==0 and 25<=i<32 and k in ('betsy','cult','seth') and n in ('Terra Blade','Influx Waver'):codes=['scale','beetle']
 if c==1 and k in ('twins','baron') and n in bows:codes=['ti1','frost']
 if c==1 and k in ('mirage','light'):codes=['chl1','h1']
 if c==2 and k=='plant':codes=['chl2','h2']
 if c==3 and i in (9,10,11,12,13) and n=='Vampire Frog Staff':codes=['obs','bee']
 if c==3 and i in (20,21,22) and n=='Optic Staff':codes=['spider','h3']
 if c==3 and 23<=i<32 and n in ('Desert Tiger Staff','Stardust Dragon Staff'):codes=['tiki','spooky']
 opts=[]
 for code in codes:
  name=labels.get(code,'Святая' if code.startswith('h') else 'Хлорофитовая' if code.startswith('chl') else 'Титановая')
  parts=[]
  for j,part in enumerate(armor[code].split(',')):
   mod='Strong' if i<23 or code.startswith('h') else 'Phantasmal' if i>=32 else 'Blessed'
   if j==2:mod='Speedy'
   if c==2 and j==0 and not (code=='meteor' and n=='Space Gun'):mod='Enchanted'
   if c==3 and j==1:mod='Shamanic'
   parts.append(row(part,'split-'+mod))
  opts.append(option(name,parts))
 return opts


def accessories_for(c,i,k,n):
 # Slots 1–6 are standard in Master, 7 needs Demon Heart, 8 is the pact slot.
 def byclass(m,r,w,s,y):return [m,r,w,s,y][c]
 emblem=byclass('Warrior Emblem','Ranger Emblem','Sorcerer Emblem','Summoner Emblem','Warrior Emblem')
 soul=byclass('BerserkerSoul','SnipersSoul','ArchWizardsSoul','ConjuristsSoul','BerserkerSoul')
 boots='Terraspark Boots'
 shield='Shield of Cthulhu'
 tooth='Stinger Necklace' if i>=9 else 'Shark Tooth Necklace'
 if i<14:
  # Goblin Battle Standard and the rescued Tinkerer require no boss kill.
  speed=['ZephyrBoots',boots] if i==13 else [boots,'Amphibian Boots']
  jump=['Bundle of Horseshoe Balloons','Fledgling Wings']
  dash=['SupremeDeathbringerFairy',shield] if i==13 else [shield,'Deerclawps' if i>=11 else 'SlimyShield'] if i>=3 else ['SlimyShield' if i==2 else 'Magiluminescence','EurusSock']
  melee=['Feral Claws','MoltenEnchant' if i>=7 else 'BorealWoodEnchant']
  magic=['Mana Flower','Celestial Cuffs'] if n!='Space Gun' else ['JungleEnchant','BorealWoodEnchant']
  specialty=byclass(melee,[tooth,'BorealWoodEnchant'],magic,
                    ['Pygmy Necklace','Feral Claws'] if i>=9 else ['Feral Claws','BorealWoodEnchant'],
                    ['White String','Feral Claws'])
  offense=byclass(['TungstenEnchant',tooth],['NinjaEnchant' if i>=2 else 'CactusEnchant','PumpkinEnchant'],
                  [tooth,'CactusEnchant'],['TungstenEnchant',tooth],['Black Counterweight','TungstenEnchant'])
  if n in ('Hive-Five','Bee Gun',"The Bee's Knees",'Beenade','Bee Keeper'):
   jump[1]='Green Horseshoe Balloon'
   offense.insert(0,'BeeEnchant')
  defense=['BionomicCluster','SparklingAdoration'] if i==13 else ['Worm Scarf','Brain of Confusion'] if i>=7 else ['FossilEnchant','Band of Regeneration']
  slots=[speed,jump,dash,specialty,offense,defense]
 elif i<32:
  wings=['Empress Wings','Fishron Wings'] if i>=28 else ['Fishron Wings',"Betsy's Wings"] if i>=27 else ["Betsy's Wings",'Frozen Wings'] if i>=26 else ['Frozen Wings','GelicWings' if i>=15 else 'Fairy Wings']
  dash=['Master Ninja Gear','CrystalAssassinEnchant'] if i>=23 else ['CrystalAssassinEnchant','SupremeDeathbringerFairy'] if i>=15 else ['SupremeDeathbringerFairy',shield]
  speed=['Soaring Insignia','AeolusBoots'] if i>=28 else ['AeolusBoots','Amphibian Boots'] if i>=20 else ['ZephyrBoots','Amphibian Boots']
  # Quivers apply to bows only. The scope requires bullets and a post-Plantera dungeon.
  gun=n not in ('Dart Rifle','Star Cannon','Super Star Shooter','FishStick')
  ranged=['Molten Quiver'] if n in bows else ['Recon Scope'] if gun and i>=23 else ['Avenger Emblem','AdamantiteEnchant'] if i>=20 else ['AdamantiteEnchant','Shark Tooth Necklace']
  specialty=byclass(['Fire Gauntlet' if i>=20 else 'Power Glove','TungstenEnchant'],ranged,
                    ['Mana Cloak','Celestial Cuffs'],['Papyrus Scarab' if i>=23 else 'Pygmy Necklace','SpiderEnchant'],
                    ['Yoyo Bag'])
  damage=['Celestial Emblem' if c==2 and i>=20 else emblem,'Destroyer Emblem' if i>=25 else 'MythrilEnchant' if c==2 else 'PalladiumEnchant']
  combat=['VerdantDoomsayerMask','MutantAntibodies'] if i==31 else ['MutantAntibodies','DubiousCircuitry'] if i>=27 else ['DubiousCircuitry','PureHeart'] if i>=20 else ['BionomicCluster','PungentEyeball']
  defense=['PrecisionSeal','Devilshield'] if i>=28 else ['Devilshield','Frozen Shield'] if i>=25 else ['Frozen Shield','Ankh Shield'] if i>=23 else ['HallowedPendant','Ankh Shield'] if i>=18 else ['Ankh Shield','Charm of Myths']
  slots=[wings,dash,speed,specialty,damage,combat,defense]
  if i==31:slots.append(['SpectreEnchant','BeetleEnchant'])
 elif i<42:
  # Champions drop component enchants. Only Cosmos gates a Force (Eridanium).
  # Use a fight-specific Force alongside the weapon synergy and pact slot.
  encounter={
   'timber':'TimberForce',  # strip defense during sustained attacks
   'terra':'NatureForce',   # close passes of the worm
   'earth':'TerraForce',    # chain lightning between hands
   'nature':'TerraForce',   # multiple heads
   'life':'SpiritForce',    # overheal and revive during the long encounter
   'death':'NatureForce',   # close-range spore bursts
   'soul':'TerraForce',     # arcs between the four hands
   'will':'TimberForce',   # strip defense during repeated passes
   'cosmos':'WillForce',    # successive hits inside the arena
   'abom':'UniverseCore',
  }[k]
  synergy=byclass('TerraForce','WillForce','TimberForce','SpiritForce','TerraForce')
  if n in ('TwilightTome','MoonBow'):synergy='EarthForce' # charge between volleys
  if n in ('EaterLauncher','Solar Eruption'):synergy='TerraForce'
  if n in ('Regurgitator','Last Prism','Terrarian'):synergy='WillForce'
  if n=='TheBigSting':synergy='TimberForce'
  if synergy==encounter:synergy='TerraForce' if encounter=='WillForce' else 'WillForce'
  # Life Force occupies the wings slot, including on the dart build.
  wings=['LifeForce','FlightMasterySoul'] if n=='TheBigSting' else ['FlightMasterySoul']
  # Both grant a dash. Prefer invulnerability during charges and grabs.
  dash=['SupersonicSoul','DeathForce']
  if k in ('terra','death','soul','will','cosmos','abom'):dash.reverse()
  # Prioritize sustained damage against the fists, proximity against the hydra,
  # and burst damage between charges on the coast.
  priority={'earth':'TimberForce','nature':'NatureForce','will':'EarthForce','death':'WillForce'}
  candidates=['SpiritForce','NatureForce','TimberForce','WillForce']
  if k in priority:candidates.insert(0,priority[k])
  pact=['CosmoForce'] if k=='abom' else [f for f in dict.fromkeys(candidates) if f not in (encounter,synergy)]
  slots=[wings,dash,['ColossusSoul'],[soul],['MarkoftheMaster'],
         [encounter],[synergy],pact[:3]]
 else:
  slots=[['DimensionSoul'],['UniverseSoul'],['MasochistSoul'],['UniverseCore'],
         ['BurningDesire'],['AnabasisCell'],['Celestial Shell'],['TerrariaSoul']]
 assert len(slots)==(6 if i<14 else 7 if i<31 else 8)
 assert i<31 or all(x.endswith(('Enchant','Force','Soul')) for x in slots[-1])
 ids=[ident(x) for slot in slots for x in slot]
 assert len(ids)==len(set(ids)),(c,k,n,slots)
 return {'slot'+str(j+1):[option('',[row(x,'0-Warding' if j<3 else '0-Menacing')]) for x in slot] for j,slot in enumerate(slots)}

def final_build(role,b):
 # Soul of Eternity combines the four souls used against Mutant.
 gear={g:b[g] for g in ('weapon','support')}
 for i in range(1,5):gear[f'slot{i}']=b[f'slot{i+3}']
 emblem,specialty={
  'warrior':('Warrior Emblem','Fire Gauntlet'),
  'ranger':('Ranger Emblem','Destroyer Emblem'),
  'mage':('Sorcerer Emblem','Celestial Emblem'),
  'summoner':('Summoner Emblem','Papyrus Scarab'),
  'yoyo':('Warrior Emblem','Destroyer Emblem'),
 }[role]
 for i,n in enumerate((emblem,specialty,'Avenger Emblem'),5):
  gear[f'slot{i}']=[option('',[row(n,'0-Menacing')])]
 parts=['EternalFlame','EternalCore','EternalLeggings']
 gear['armor']=[option('Вечность',[row(n,x['prefix']) for n,x in zip(parts,b['armor'][0]['items'])])]
 gear['slot8']=[option('',[row('EternitySoul','0-Menacing')])]
 return gear

def variants():
 classes=db['classes']={}
 for role,label,n in zip(['warrior','ranger','mage','summoner','yoyo'],['Воин','Стрелок','Маг','Призыватель','Воин йо-йо'],["Night's Edge",'Megashark','Rainbow Rod','Imp Staff','Terrarian']):
  classes[role]=dict(name=label,icon=ident(n),builds={})
 db['guidebook']=reference(ident)
 db['tracker']=tracker(ident)
 db['linked']={}
 for c,(role,v) in enumerate(classes.items()):
  db['linked'][role]={}
  v['builds']={}
  for i,k in enumerate(O):
   b=v['builds'][k]={'weapon':weapons(c,i,k)}
   links=[]
   for j,n in enumerate(choices[k][c]):
    gear={**provisions(c,i,n,row),'armor':suits_for(c,i,k,n),**accessories_for(c,i,k,n)}
    if c!=3:gear['support'][0]['items'].append(weapons(3,i,k)[0]['items'][0])
    if not j:b.update(gear)
    links.append({g:opts for g,opts in gear.items() if opts!=b[g]})
   if any(links):db['linked'][role][k]=links
  v['builds']['final']=final_build(role,v['builds']['mutant'])
  links=db['linked'][role].get('mutant',[])
  if links:
   db['linked'][role]['final']=[{'support':x['support']} if 'support' in x else {} for x in links]
 return db


