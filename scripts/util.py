from fetch import *
def clean(s):return ' '.join(html.unescape(re.sub('<[^>]*>',' ',re.sub(r'<(script|style).*?</\1>','',s,flags=re.S))).split())
def page(n):return clean(read(n).split('mw-parser-output">')[-1].split('<!-- NewPP')[0])
def imgs(n):return re.findall('<img [^>]*?src="([^"]+)',read(n))
def tree():return [o['path'] for o in json.loads(read('tree'))['tree']]
