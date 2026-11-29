from pathlib import Path
from html import escape
from html.parser import HTMLParser
from datetime import datetime, timezone, timedelta
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import hashlib, json, os, re, sys
ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/'assets'
OWNER='realximanta'
PROJECTS=[('fampay-autopay','FamPay Autopay','Payment automation toolkit','Web / JavaScript','#84aafa','wallet'),('daymark','daymark','Private digital journal','Android / Kotlin','#a99bff','book'),('PDF-helper','PDF Helper','Offline document toolkit','Android / Kotlin','#f1a18a','file'),('cf-telegram-bot','cf-telegram-bot','Cloudflare DNS via Telegram','Python / Cloudflare API','#f5a65b','cloud')]
RELEASE_REPOS=[p[0] for p in PROJECTS]+['Pluck','daybell','bannerforge','jdsg-college','ximanta-gitfetcher','Hostly','portcullis-bot','MorningByte','deepseek-backup','jdsg-hs-website','daymark-app']
THEMES={'dark':('#0b1218','#111d23','#eaf7f3','#a0b7b3','#29413e','#55e2bb'), 'light':('#f2faf7','#ffffff','#152d28','#48675e','#c5ded5','#087d65')}
ICONS={'download':'M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4','book':'M12 5v15M3 4q5-2 9 1 4-3 9-1v15q-5-2-9 1-4-3-9-1z','file':'M5 3h10l4 4v14H5zM14 3v5h5M8 12h8m-8 4h6','bell':'M5 17h14l-2-4V9a5 5 0 0 0-10 0v4zM10 20h4','wallet':'M3 6h18v14H3zM3 9h18m-6 5h6','terminal':'M3 4h18v16H3zM7 9l4 3-4 3m6 0h4','cloud':'M6 17h13a4 4 0 0 0 0-8 6 6 0 0 0-11-2 5 5 0 0 0-2 10z'}
def svg(w,h,body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>\n'
def txt(x,y,s,size,fill,weight=400,extra=''): return f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill}" {extra}>{escape(str(s))}</text>'
def save(name,content): (ASSETS/name).write_text(content,encoding='utf-8')
def frame(w,h,bg,border): return f'<rect x="0.75" y="0.75" width="{w-1.5}" height="{h-1.5}" rx="14" fill="{bg}" stroke="{border}" stroke-width="1.5"/>'
def render_daily_hero(day):
 label=day.strftime('%d %b %Y').upper()
 body=f'''<title>XIMANTA | Independent builder</title>
 <desc>Emerald flame banner. Updated daily by GitHub Actions on {label} UTC.</desc>
 <defs>
  <linearGradient id="base" x1="0%" y1="0%" x2="100%" y2="90%"><stop stop-color="#0a1118"/><stop offset="1" stop-color="#113b31"/></linearGradient>
  <radialGradient id="halo"><stop stop-color="#39e6b3" stop-opacity=".28"/><stop offset="1" stop-color="#39e6b3" stop-opacity="0"/></radialGradient>
  <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#6affe0" stroke-opacity=".07"/></pattern>
  <clipPath id="panel"><rect width="720" height="260" rx="12"/></clipPath>
 </defs>
 <style>
  @keyframes orbit {{ to {{ transform: rotate(1turn); }} }}
  @keyframes breathe {{ 0%,100% {{ opacity: .65; }} 50% {{ opacity: 1; }} }}
  @media (prefers-reduced-motion: no-preference) {{
   .orbit {{ transform-origin: 586px 129px; animation: orbit 36s linear infinite; }}
   .glow {{ animation: breathe 5.2s ease-in-out infinite; }}
  }}
 </style>
 <g clip-path="url(#panel)">
  <rect width="720" height="260" fill="url(#base)"/>
  <rect width="720" height="260" fill="url(#grid)"/>
  <circle class="glow" cx="586" cy="129" r="123" fill="url(#halo)"/>
  <circle cx="586" cy="129" r="83" fill="none" stroke="#63d8b3" stroke-opacity=".22"/>
  <circle class="orbit" cx="586" cy="129" r="94" fill="none" stroke="#6ff3c6" stroke-width="1.5" stroke-dasharray="7 16 2 22" stroke-opacity=".5"/>
  <g fill="#76efd0">
   <circle class="glow" cx="507" cy="186" r="2" opacity=".55"/>
   <circle cx="539" cy="54" r="1.6" opacity=".45"/>
   <circle cx="653" cy="174" r="2" opacity=".68"/>
   <circle cx="652" cy="72" r="1" opacity=".55"/>
  </g>
  <g transform="translate(530 63)" stroke-linejoin="round">
   <path d="M55 132C4 112 5 79 29 53 44 35 46 20 40 3 69 19 76 42 68 65 88 55 96 36 94 20 129 59 132 107 55 132Z" fill="#2b9c7b" fill-opacity=".23" stroke="#5cf0c2" stroke-width="2.8"/>
   <path d="M56 123C30 111 33 90 49 76 59 65 62 54 59 45 81 67 74 82 70 88 88 82 94 71 95 65 110 91 93 113 56 123Z" fill="#5cf0c2" fill-opacity=".33" stroke="#8affd4" stroke-width="1.1"/>
  </g>
  <g font-family="DejaVu Sans, Arial, sans-serif">
   <text x="32" y="36" fill="#6de8c2" font-size="13" font-weight="700" letter-spacing="2">X / INDEPENDENT BUILDER</text>
   <text x="29" y="110" fill="#eaf7f3" font-size="65" font-weight="700" letter-spacing="-3">XIMANTA</text>
   <rect class="glow" x="376" y="101" width="27" height="8" rx="1" fill="#55e2bb"/>
   <text x="32" y="146" fill="#c8dad5" font-size="21">From curiosity to working software.</text>
   <text x="32" y="187" fill="#9bd5c7" font-size="13">ANDROID / AUTOMATION / OPEN SOURCE</text>
   <path d="M32 207H440" stroke="#31554d"/>
   <text x="32" y="234" fill="#6ee5bf" font-size="13" letter-spacing="1">ASSAM, INDIA   •   XIMANTA.XYZ</text>
  </g>
  <text x="586" y="240" fill="#a0c2b6" font-family="DejaVu Sans Mono, monospace" font-size="10" text-anchor="middle" letter-spacing=".75">UPDATED {label} UTC</text>
 </g>
 <rect x=".75" y=".75" width="718.5" height="258.5" rx="12" fill="none" stroke="#2c5148" stroke-width="1.5"/>'''
 return svg(720,260,body)

def brand():
 for mode,(bg,card,fg,muted,border,accent) in THEMES.items():
  hero=f'<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="{bg}"/><stop offset="1" stop-color="{("#153c35" if mode=="dark" else "#d5f3e9")}"/></linearGradient><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{accent}" opacity=".08"/></pattern></defs>'
  hero+=frame(600,220,'url(#bg)',border)+'<rect x="1" y="1" width="598" height="218" rx="14" fill="url(#grid)"/>'
  hero+=f'<circle cx="503" cy="111" r="79" fill="none" stroke="{accent}" opacity=".16"/><circle cx="503" cy="111" r="91" fill="none" stroke="{accent}" opacity=".09" stroke-dasharray="3 8"/>'
  hero+=f'<g transform="translate(443 35) scale(1.05)" fill="none" stroke="{accent}" stroke-linejoin="round"><path d="M55 132C4 112 5 79 29 53 44 35 46 20 40 3 69 19 76 42 68 65 88 55 96 36 94 20 129 59 132 107 55 132Z" stroke-width="2.6"/><path d="M56 123C30 111 33 90 49 76 59 65 62 54 59 45 81 67 74 82 70 88 88 82 94 71 95 65 110 91 93 113 56 123Z" fill="{accent}" fill-opacity=".14" stroke-width="1.3"/></g>'
  for x,y,v in [(420,23,'01'),(555,25,'10'),(563,171,'01'),(425,196,'10')]: hero+=txt(x,y,v,12,accent,400,'opacity=".38"')
  hero+=txt(26,38,'INDEPENDENT DEVELOPER  /  01',13,accent,700,'letter-spacing="1.5"')
  hero+=txt(24,103,'XIMANTA',57,fg,800,'letter-spacing="-1.8"')+f'<rect x="290" y="94" width="28" height="7" rx="1" fill="{accent}"/>'
  hero+=txt(27,136,'Building software that matters.',22,muted)+txt(27,185,'ASSAM, INDIA  /  OPEN SOURCE',14,accent,700,'letter-spacing="1"')
  save(f'hero-{mode}.svg',svg(600,220,hero))
  for slug,name,desc,stack,col,ic in PROJECTS:
   c=col if mode=='dark' else {'download':'#087d65','book':'#6651bb','file':'#a54c36','wallet':'#365eb2','cloud':'#a95714'}[ic]
   body=frame(600,108,card,border)+f'<rect x="13" y="15" width="5" height="78" rx="2.5" fill="{c}"/><rect x="30" y="24" width="58" height="58" rx="13" fill="{c}" fill-opacity=".12"/><g transform="translate(40 34) scale(1.6)" stroke="{c}" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{ICONS[ic]}"/></g>'
   body+=txt(105,38,name,25,fg,700)+txt(105,62,desc,19,muted)+txt(105,86,stack,14,c,600)+txt(566,40,'↗',27,c,700)
   save(f'{slug.lower()}-{mode}.svg',svg(600,108,body))
def activity(weeks=None):
 for mode,(bg,card,fg,muted,border,accent) in THEMES.items():
  body=frame(620,432,card,border)
  body+=f'<circle cx="30" cy="35" r="10" fill="{accent}" opacity=".13"/><circle cx="30" cy="35" r="5" fill="{accent}"/>'
  body+=txt(48,41,'CONTRIBUTION ACTIVITY',17,accent,700,'letter-spacing="2.5"')
  days={ (i,d['weekday']): d for i,w in enumerate(weeks or []) for d in w['contributionDays'] }
  total=sum(d['contributionCount'] for d in days.values())
  headline=f'{total:,} contributions' if days else 'Awaiting first sync'
  body+=txt(24,109,headline,38,fg,700,'style="font-family:Georgia, DejaVu Serif, serif"')
  body+=txt(25,150,'Public GitHub contributions, refreshed automatically.' if days else 'The profile workflow loads real contributions.',20,muted)
  palette=['#1e3235','#155445','#16856b','#25b58b','#65e8bb'] if mode=='dark' else ['#e1eee8','#b4e5d1','#73c9a7','#238e71','#086b53']
  maxcount=max([d['contributionCount'] for d in days.values()]+[1])
  for i in range(26):
   for j in range(7):
    d=days.get((i,j)); n=d['contributionCount'] if d else 0
    level=0 if n==0 else min(4,1+int(3*n/maxcount))
    title=f'<title>{escape(d["date"])}: {n} contributions</title>' if d else ''
    body+=f'<rect x="{24+i*22}" y="{190+j*25}" width="18" height="19" rx="3" fill="{palette[level]}" opacity="{1 if d or not days else .45}">{title}</rect>'
  body+=txt(24,398,'LAST 26 WEEKS',17,muted,600,'letter-spacing="1"')
  body+=txt(596,398,'PUBLIC ACTIVITY' if days else 'NOT SYNCED',17,muted,600,'text-anchor="end" letter-spacing="1"')
  save(f'activity-{mode}.svg',svg(620,432,body))
def arrow(x,y,color):
 return f'<path d="M{x-8} {y+8}l16-16m-11 0h11v11" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
def release_markup(items):
 labels={p[0]:p[1] for p in PROJECTS}
 lines=['<p>','<img src="assets/v4-feed-head.svg" width="100%" alt="Automated release feed"><br>']
 for i,(date,slug,tag,url) in enumerate(items,1):
  name=labels.get(slug,slug); label=f'{name}, {tag}, published {date[:10]}'
  key=hashlib.sha256(f'{label}\n{url}'.encode()).hexdigest()[:16]
  file=f'v4-release-{key}.svg'
  bg,fg,muted,edge,accent='#111d23','#eaf7f3','#a0b7b3','#29413e','#68d8ba'
  display=tag if len(tag)<=19 else tag[:18]+'…'
  body=f'<path d="M1 0H619V70H1Z" fill="{bg}"/><path d="M1 0V70M619 0V70M24 69H596" fill="none" stroke="{edge}"/>'
  body+=txt(26,29,name,24,fg,700)+txt(27,54,date[:10],17,muted)
  body+=txt(558,40,display,20,accent,700,'text-anchor="end"')+arrow(581,34,accent)
  save(file,svg(620,70,body))
  lines.append(f'<a href="{escape(url,quote=True)}"><img src="assets/{file}" width="100%" alt="{escape(label,quote=True)}"></a><br>')
 if not items: lines.append('No stable releases found.<br>')
 lines.append('<a href="https://github.com/realximanta/realximanta/actions"><img src="assets/v4-feed-tail.svg" width="100%" alt="View workflow"></a>')
 return '\n'.join(lines+['</p>'])
def api(url, token, data=None):
 headers={'Accept':'application/vnd.github+json','User-Agent':'ximanta-profile-builder'}
 if token: headers['Authorization']='Bearer '+token
 if data: headers['Content-Type']='application/json'
 with urlopen(Request(url,headers=headers,data=json.dumps(data).encode() if data else None),timeout=20) as r: return json.load(r)
class CalendarParser(HTMLParser):
 def __init__(self):
  super().__init__()
  self.dates={}; self.counts={}; self.tip=None
 def handle_starttag(self, tag, attrs):
  a=dict(attrs)
  if tag=='td' and a.get('data-date') and a.get('id'):
   self.dates[a['id']]=a['data-date']
  if tag=='tool-tip':
   self.tip=a.get('for')
 def handle_data(self, data):
  if self.tip:
   m=re.match(r'(No|[0-9,]+) contributions? on ',data.strip())
   if m: self.counts[self.tip]=0 if m[1]=='No' else int(m[1].replace(',',''))
 def handle_endtag(self, tag):
  if tag=='tool-tip': self.tip=None
def public_weeks():
 req=Request(f'https://github.com/users/{OWNER}/contributions',headers={'User-Agent':'ximanta-profile-builder','Accept':'text/html'})
 with urlopen(req,timeout=25) as res:
  parser=CalendarParser()
  parser.feed(res.read(2_000_000).decode())
 groups={}
 latest=datetime.now(timezone.utc).date()
 first=latest-timedelta(days=(latest.weekday()+1)%7+25*7)
 seen=set()
 for key,day in sorted(parser.dates.items(),key=lambda pair:pair[1]):
  d=datetime.fromisoformat(day).date()
  if d<first or d>latest: continue
  if key not in parser.counts or day in seen: raise ValueError('Unexpected public contribution calendar')
  seen.add(day)
  offset=(d-first).days
  groups.setdefault(offset//7,[]).append({'date':day,'weekday':offset%7,'contributionCount':parser.counts[key]})
 if len(seen)<175 or len(groups) not in (25,26): raise ValueError('Missing public calendar data')
 return [{'contributionDays':g} for g in groups.values()]
def update():
 failed=False
 try:
  activity(public_weeks())
 except Exception as e: print('Contribution sync failed; preserving previous asset:',type(e).__name__,file=sys.stderr); failed=True
 try:
  items=[]
  for slug in RELEASE_REPOS:
   repo=f'{OWNER}/{slug}'
   # Unauthenticated public REST request avoids repository-scoped token restrictions.
   try:
    releases=api(f'https://api.github.com/repos/{repo}/releases?per_page=10','')
   except HTTPError as e:
    if e.code == 404: continue
    raise
   stable=[]
   for r in releases:
    if not r.get('draft') and not r.get('prerelease') and r.get('published_at') and r['html_url'].lower().startswith(f'https://github.com/{repo}/releases/'.lower()):
     stable.append((r['published_at'],slug,r['tag_name'],r['html_url']))
   if stable: items.append(max(stable))
  rendered=release_markup(sorted(items,reverse=True)[:6])
  path=ROOT/'README.md'; content=path.read_text(); a='<!-- RELEASES:START -->'; b='<!-- RELEASES:END -->'; before,sep,rest=content.partition(a); _,sep2,after=rest.partition(b)
  if not sep or not sep2: raise ValueError('Missing release markers')
  path.write_text(before+a+'\n\n'+rendered+'\n\n'+b+after)
  for stale in ASSETS.glob('v4-release-*.svg'):
   if re.fullmatch(r'v4-release-[0-9a-f]{16}\.svg',stale.name) and stale.name not in rendered: stale.unlink()
 except Exception as e: print('Release sync failed; preserving previous list:',type(e).__name__,file=sys.stderr); failed=True
 return failed
if __name__=='__main__':
 ASSETS.mkdir(exist_ok=True); brand()
 save('v4-hero.svg',render_daily_hero(datetime.now(timezone.utc).date()))
 if not (ASSETS/'activity-dark.svg').exists() or not (ASSETS/'activity-light.svg').exists(): activity()
 if '--sync' in sys.argv: sys.exit(1 if update() else 0)
