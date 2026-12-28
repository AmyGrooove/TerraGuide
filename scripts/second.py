from util import *
import time
for n in 'Trusted_Key Suspicious_Looking_Gizmo Overloading_Crystal Pandora%27s_Cup One-Shot Paraffin Snow_Beacon Sinister_Candle Tectonic_Key Amber_Mirror Vulcan'.split():
 fetch(('check'+n,'https://splitmod.wiki.gg/wiki/'+n))
 time.sleep(8)
