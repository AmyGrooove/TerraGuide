from util import *
import time,gzip
for x,y in sorted(mods,key=lambda t:t[1]!='Split'):
 if x=='2815540735':continue
 n='log'+x
 if os.path.exists(source_path(n)) and 'Update:' in page(n): continue
 fetch((n,'https://steamcommunity.com/sharedfiles/filedetails/changelog/'+x))
 if os.path.isfile(source_path(n)):
  b=open(source_path(n),'rb').read()
  if b.startswith(b'\x1f'):open(source_path(n),'wb').write(gzip.decompress(b))
  if 'too many requests' in page(n):break
 time.sleep(4)
