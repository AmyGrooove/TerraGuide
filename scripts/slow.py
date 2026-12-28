from util import *
import time
q=list(zip('bshot bmirage binsurgent sgizmo stectonic strusted scup solympic soverload bdeer'.split(),'One-Shot Mirage Insurgent Suspicious_Looking_Gizmo Tectonic_Key Trusted_Key Pandora%27s_Cup Olympic_Torch Overloading_Crystal Deerclops'.split()))
for n,k in q:
 n=str(image_path(n))
 for attempt in range(3):
  if os.path.exists(n) and open(n,'rb').read(4)==b'\x89PNG':break
  subprocess.run(['curl.exe','-Ls','--max-time','15','https://'+('terraria' if k=='Deerclops' else 'splitmod')+'.wiki.gg/images/'+k+'.png','-o',n])
  if os.path.exists(n) and open(n,'rb').read(4)==b'\x89PNG':break
  time.sleep(61)
 time.sleep(7)
