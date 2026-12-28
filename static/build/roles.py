import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'scripts'))
from util import *
from pathlib import Path
import urllib.parse as url
from gen import D as db
I=db['items'];R=db['recipes'];art=db['art'];B=db['bosses'];O=db['order'];P=db['prefixes']
V={x['DisplayName']:x for x in json.loads(read('Terraria_Vanilla_1.4.4_Export.json'))}
td={x['id']:x['key'] for x in json.loads(read('tditems')) if 'key' in x}
RU=json.loads(read('ru-RU.json'))['items']
langs=[read(l+'Mods.FargowiltasSouls.Items.hjson') for l in ['ru-RU','en-US']]
def pic(n):return 'eq'+V[n]['ID']+'.png' if n in V else 'cl'+n+'.png'
armor={
'gold':'Gold Helmet,Gold Chainmail,Gold Greaves','jungle':'Jungle Hat,Jungle Shirt,Jungle Pants','flinx':'Gold Helmet,Flinx Fur Coat,Gold Greaves','fossil':'Fossil Helmet,Fossil Plate,Fossil Greaves','molten':'Molten Helmet,Molten Breastplate,Molten Greaves','meteor':'Meteor Helmet,Meteor Suit,Meteor Leggings','bee':'Bee Headgear,Bee Breastplate,Bee Greaves','necro':'Necro Helmet,Necro Breastplate,Necro Greaves','frost':'Frost Helmet,Frost Breastplate,Frost Leggings','spider':'Spider Mask,Spider Breastplate,Spider Greaves','adam':'Adamantite Headgear,Adamantite Breastplate,Adamantite Leggings','turtle':'Turtle Helmet,Turtle Scale Mail,Turtle Leggings','beetle':'Beetle Helmet,Beetle Shell,Beetle Leggings','bow':'Shroomite Headgear,Shroomite Breastplate,Shroomite Leggings','gun':'Shroomite Mask,Shroomite Breastplate,Shroomite Leggings','spectre':'Spectre Mask,Spectre Robe,Spectre Pants','spooky':'Spooky Helmet,Spooky Breastplate,Spooky Leggings','solar':'Solar Flare Helmet,Solar Flare Breastplate,Solar Flare Leggings','vortex':'Vortex Helmet,Vortex Breastplate,Vortex Leggings','nebula':'Nebula Helmet,Nebula Breastplate,Nebula Leggings','star':'Stardust Helmet,Stardust Plate,Stardust Leggings','styx':'StyxCrown,StyxChestplate,StyxLeggings'}
for j,n in enumerate(['Mask','Helmet','Headgear','Hood']):armor['h'+str(j)]='Hallowed '+n+',Hallowed Plate Mail,Hallowed Greaves'
