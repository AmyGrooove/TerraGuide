from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'static/build'))
from advfetch import get
import variants as guide
from image_paths import image_path

# Collect icon requests before downloading missing local artwork.
def register(filename):
    missing.add(filename)
    return 'static/img/'+filename

if __name__=='__main__':
    missing=set()
    guide.image_url=register
    guide.variants()
    missing={f for f in missing if not image_path(f).is_file()}
    get([f[2:-4] for f in missing if f.startswith('cl')])
    guide.batch([(guide.pic(n),'https://raw.githubusercontent.com/Mowiewowie/Terraria-Tree/HEAD'+guide.url.quote(v['IconUrl']))
                 for n,v in guide.V.items() if guide.pic(n) in missing])
