from pathlib import Path
from urllib.parse import quote

PROJECT = Path(__file__).resolve().parents[1]
IMAGES = PROJECT / 'static/img'

def image_path(name):
    if not name:
        return None
    path = IMAGES / name
    if path.suffix.lower() in ('','.png'):
        gif = path.with_suffix('.gif') if path.suffix else IMAGES / (name + '.gif')
        if gif.is_file():
            return gif
    if path.suffix.lower() not in ('.png', '.gif'):
        for suffix in ('.png', '.gif'):
            candidate = IMAGES / (name + suffix)
            if candidate.is_file():
                return candidate
        return IMAGES / (name + '.png')
    return path

def image_url(name):
    path = image_path(name)
    if not path or not path.is_file():
        raise FileNotFoundError(name)
    return quote(path.relative_to(PROJECT).as_posix())
