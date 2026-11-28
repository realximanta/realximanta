"""Update only the README's delimited release block with verified release data."""
import argparse
import datetime as dt
import json
import os
import re
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
OWNER = 'realximanta'
PROJECTS = {
    'Pluck':'Pluck', 'daymark':'daymark', 'PDF-helper':'PDF Helper',
    'daybell':'daybell', 'fampay-autopay':'FamPay Autopay', 'bannerforge':'bannerforge',
}
START, END = '<!-- RELEASES:START -->', '<!-- RELEASES:END -->'

def get_releases():
    headers = {'Accept':'application/vnd.github+json',
               'User-Agent':'realximanta-profile-readme/1.0',
               'X-GitHub-Api-Version':'2022-11-28'}
    if os.getenv('GH_TOKEN'):
        headers['Authorization'] = 'Bearer ' + os.environ['GH_TOKEN']
    records = {}
    for repo in PROJECTS:
        api = f'https://api.github.com/repos/{OWNER}/{repo}/releases/latest'
        try:
            with urlopen(Request(api,headers=headers), timeout=20) as response:
                records[repo] = json.load(response)
        except HTTPError as err:
            if err.code != 404:
                raise
            # Distinguish a known public project with no stable release from lost access.
            with urlopen(Request(api.rsplit('/releases/',1)[0],headers=headers),timeout=20):
                continue
    return records

def render(records):
    rows = []
    for repo, item in records.items():
        if repo not in PROJECTS or item.get('draft') or item.get('prerelease'):
            continue
        tag = item['tag_name']
        day = dt.date.fromisoformat(item['published_at'][:10])
        label = re.sub(r'([\\`*_[\]<>|])',r'\\\1',tag.replace('\n',' '))
        href = f'https://github.com/{OWNER}/{repo}/releases/tag/{quote(tag,safe="")}'
        rows.append((day,PROJECTS[repo],label,href))
    if not rows:
        raise ValueError('No verified releases found; not overwriting the existing list.')
    rows.sort(key=lambda r:(-r[0].toordinal(),r[1].lower()))
    lines = ['| Project | Latest release | Published |','| :-- | :-- | :-- |']
    lines.extend(f'| {name} | [{label}]({href}) | {day:%d %b %Y} |' for day,name,label,href in rows)
    lines.append('\n<sub>Automatically updated via GitHub Actions.</sub>')
    return '\n'.join(lines)

if __name__ == '__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--seed', type=Path, help='Use a verified release snapshot for the first render.')
    opt=ap.parse_args()
    readme=ROOT/'README.md'
    current=readme.read_text(encoding='utf-8')
    if current.count(START)!=1 or current.count(END)!=1 or current.index(START)>current.index(END):
        raise ValueError('README release markers are missing, ambiguous, or reversed.')
    payload=render(json.loads(opt.seed.read_text()) if opt.seed else get_releases())
    head,_=current.split(START,1)
    _,tail=current.split(END,1)
    result=head+START+'\n\n'+payload+'\n\n'+END+tail
    if result!=current:
        readme.write_text(result,encoding='utf-8')
