"""Generate this profile's SVGs. Activity comes from GitHub's public calendar."""
import argparse
import calendar
import datetime as dt
import json
import re
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
USER = "realximanta"
INK, MUTED, MINT = "#eff5f4", "#8da4a0", "#00ddb1"
PROJECTS = (
    ("pluck", "Pluck", "Universal media downloader", "#75d6b5", '<path d="M12 3v12m-5-5 5 5 5-5M4 15v4a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-4"/>'),
    ("daymark", "daymark", "Private digital journal", "#b5a7ff", '<path d="M12 5v16m0-16C8 2 5 3 2 3v16c4 0 7 0 10 2 3-2 6-2 10-2V3c-3 0-6-1-10 2Z"/>'),
    ("pdf-helper", "PDF Helper", "Offline document toolkit", "#f0a58e", '<rect x="4" y="2.5" width="16" height="19" rx="4"/><path d="M8 9h8m-8 5h5"/>'),
    ("daybell", "daybell", "Local-first reminders", "#f0cb81", '<path d="M3 16c1-3 1-5 2-8a7 7 0 0 1 14 0c1 3 1 5 2 8v1H3Zm6 3a3 3 0 0 0 6 0"/>'),
    ("fampay-autopay", "FamPay Autopay", "Payment automation", "#83b4f5", '<path d="M18 6V4H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h16v-5m0-5V7H4a2 2 0 0 1-2-2"/><path d="M17 11h5v5h-5a2.5 2.5 0 0 1 0-5Z"/>'),
    ("bannerforge", "bannerforge", "Terminal design toolkit", "#76d1de", '<rect x="2.5" y="3" width="19" height="18" rx="4"/><path d="m7 9 3 3-3 3m6 0h4"/>'),
)

def svg(path, w, h, title, body):
    out = ROOT / 'assets' / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title>\n{body}\n</svg>\n', encoding='utf-8')

def txt(x, y, size, color, value, more=''):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" {more}>{escape(str(value))}</text>'

def arrow(x, y, size, color):
    return (f'<path d="M{x} {y+size}l{size} {-size}m{-size} 0h{size}v{size}" '
            f'fill="none" stroke="{color}" stroke-width="{size/6}" stroke-linecap="round" stroke-linejoin="round"/>')

def static():
    bits = ''.join(txt(x, y, 17, "#4e9a8f", '01' if (i+j)%2==0 else '10')
                   for j,y in enumerate(range(31,181,45))
                   for i,x in enumerate(range(617+j*26,961,109)))
    outer = "M785 343C697 315 655 277 668 229C677 195 710 168 719 130C725 103 723 80 714 57C765 87 809 144 789 202C842 181 876 132 854 78C892 132 910 187 902 235C893 285 839 326 785 343Z"
    inner = "M786 329C745 311 733 286 742 256C750 230 779 199 778 165C777 156 776 151 774 144C800 164 825 205 804 241C827 232 849 214 850 194C874 241 864 282 833 305C817 317 803 324 786 329Z"
    svg('hero.svg',940,400,'XIMANTA — Independent Developer',f'''
<defs>
  <linearGradient id="base" x2="1" y2="1"><stop stop-color="#0b1519"/><stop offset="1" stop-color="#102825"/></linearGradient>
  <radialGradient id="glow"><stop stop-color="#008b78" stop-opacity=".34"/><stop offset="1" stop-color="#008b78" stop-opacity="0"/></radialGradient>
  <clipPath id="frame"><rect width="940" height="400" rx="17"/></clipPath>
</defs>
<g clip-path="url(#frame)">
<rect width="940" height="400" fill="url(#base)"/>
<ellipse cx="779" cy="211" rx="334" ry="278" fill="url(#glow)"/>
<g font-family="monospace" opacity=".54">{bits}</g>
<path d="{outer}" fill="#055e52" fill-opacity=".19" stroke="#00d5b0" stroke-width="4.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="{inner}" fill="#00ddb1" fill-opacity=".10" stroke="#79ead6" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round"/>
<g font-family="Arial,Helvetica,sans-serif">
{txt(46,61,22,'#80b8ae','INDEPENDENT DEVELOPER','letter-spacing="4"')}
{txt(44,177,83,INK,'XIMANTA','font-weight="800" letter-spacing="-2"')}<path d="M413 181h36" stroke="{MINT}" stroke-width="9"/>
{txt(46,235,27,'#acc2be','Building software that matters.')}
{txt(46,348,23,'#28d9ba','ASSAM, INDIA // OPEN SOURCE')}
</g></g>''')
    for name,label,w in [('portfolio','Portfolio',104),('instagram','Instagram',112),('x','X',45),('contact','Contact',93)]:
        svg(f'buttons/{name}.svg',w,32,label,
            f'<rect width="{w}" height="32" rx="8" fill="#162224"/>'+txt(10,21,14,'#d2e7e3',label,'font-family="Georgia,serif" letter-spacing=".7"')+arrow(w-17,12,6,'#d2e7e3'))
    for slug,name,description,accent,icon in PROJECTS:
        svg(f'projects/{slug}.svg',454,322,name+' — '+description,f'''
<rect x="1.5" y="1.5" width="451" height="319" rx="21" fill="#10171c" stroke="#23312e" stroke-width="3"/>
<g transform="translate(32 35) scale(1.6)" stroke="{accent}" fill="none" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{icon}</g>
<g font-family="Georgia,serif">
{txt(30,151,40,INK,name,'letter-spacing="2"')}
{txt(30,218,25,MUTED,description,'letter-spacing="1.8"')}
{txt(30,280,24,accent,'Explore repository','letter-spacing="1.4"')}{arrow(280,264,13,accent)}
</g>''')

class ContributionHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}
        self.total = None
        self.header = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('td','rect') and 'data-date' in a and 'data-level' in a:
            self.days[a['data-date']] = int(a['data-level'])
        if a.get('id') == 'js-contribution-activity-description':
            self.header = True

    def handle_endtag(self, tag):
        if tag == 'h2':
            self.header = False

    def handle_data(self, data):
        if self.header:
            m = re.search(r'([\d,]+)\s+contributions?',data)
            if m:
                self.total = int(m[1].replace(',',''))

def download_calendar():
    request = Request(f'https://github.com/users/{USER}/contributions',
                      headers={'User-Agent':'realximanta-profile-readme/1.0','Accept':'text/html'})
    with urlopen(request, timeout=25) as response:
        page = response.read(2_000_000).decode()
    parser = ContributionHTML()
    parser.feed(page)
    if parser.total is None:
        match = re.search(r'([\d,]+)\s+contributions?\s+in\s+the\s+last\s+year',page)
        if match:
            parser.total = int(match[1].replace(',',''))
    return {'days':parser.days,'total':parser.total}

def draw_activity(data):
    days = {dt.date.fromisoformat(d):v for d,v in data['days'].items()}
    if not 350 <= len(days) <= 380 or any(v not in range(5) for v in days.values()):
        raise ValueError('GitHub calendar was incomplete; leaving the existing graph unchanged.')
    first = min(days)
    start = first - dt.timedelta(days=(first.weekday()+1)%7)
    end = max(days)
    if (end-start).days//7>53 or len(days) != (end-first).days + 1:
        raise ValueError('Calendar dates are not one continuous year.')
    for theme,p in {
        'dark': ('#10171c','#23312e',INK,'#a4bbb6',('#213032','#145746','#167d61','#0daf86','#20e0b3')),
        'light': ('#f1f9f6','#b9d7cc','#132d26','#405c54',('#dfede7','#a8e2ce','#65c7a8','#239f7d','#086b52')),
    }.items():
        bg,border,fg,muted,levels=p
        total=data.get('total')
        title=f'{total:,} contributions in the last year' if isinstance(total,int) else 'GitHub contributions in the last year'
        out=[f'<rect x="1" y="1" width="938" height="247" rx="16" fill="{bg}" stroke="{border}" stroke-width="2"/>',
             f'<g font-family="Arial,sans-serif">{txt(27,39,22,fg,title,"font-weight=\"600\"")}']
        for d in sorted(days):
            i=(d-start).days
            x=59+i//7*16
            y=84+i%7*16
            out.append(f'<rect x="{x}" y="{y}" width="12" height="12" rx="2" fill="{levels[days[d]]}"/>')
            if d.day <= 7 and (d.weekday()+1)%7 == 0:
                out.append(txt(x,73,12,muted,calendar.month_abbr[d.month]))
        for y,label in [(109,'Mon'),(141,'Wed'),(173,'Fri')]:
            out.append(txt(25,y,12,muted,label))
        out.append(txt(27,224,12,muted,f'Data from GitHub · {end:%d %b %Y}'))
        out.append(txt(769,224,12,muted,'Less'))
        out.extend(f'<rect x="{803+i*16}" y="214" width="12" height="12" rx="2" fill="{col}"/>' for i,col in enumerate(levels))
        out.append(txt(885,224,12,muted,'More')+'</g>')
        svg(f'activity/contributions-{theme}.svg',940,249,title,'\n'.join(out))

if __name__ == '__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--calendar', type=Path, help='Seed from a capture of the public GitHub calendar.')
    ap.add_argument('--static-only',action='store_true')
    opt=ap.parse_args()
    if not opt.static_only:
        draw_activity(json.loads(opt.calendar.read_text()) if opt.calendar else download_calendar())
    static()
