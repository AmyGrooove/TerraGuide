from util import *
import time,gzip
time.sleep(75)
for x,y in mods[19:31]:
 n='last'+x
 fetch((n,'https://steamcommunity.com/sharedfiles/filedetails/changelog/'+x))
 if os.path.isfile(source_path(n)):
  b=open(source_path(n),'rb').read()
  if b.startswith(b'\x1f'):open(source_path(n),'wb').write(gzip.decompress(b))
  if 'too many requests' in page(n):break
 time.sleep(8)
