#!/usr/bin/env python3
"""Add a source without pretending it has been reviewed."""
import argparse,json,pathlib,re
from urllib.parse import urlparse,parse_qs
ROOT=pathlib.Path(__file__).resolve().parents[1]

def main():
    p=argparse.ArgumentParser()
    p.add_argument('url')
    p.add_argument('--speaker',required=True)
    p.add_argument('--topic',required=True)
    a=p.parse_args()
    u=urlparse(a.url)
    if u.hostname in {'youtube.com','www.youtube.com'} and u.path=='/watch':
        ident=parse_qs(u.query).get('v',[''])[0]
    elif u.hostname=='youtu.be':
        ident=u.path.strip('/')
    else:
        p.error('Expected a YouTube watch or youtu.be URL')
    if not re.fullmatch(r'[A-Za-z0-9_-]{11}',ident):
        p.error('Invalid video ID')
    path=ROOT/'sources/videos.json'
    entries=json.loads(path.read_text())
    if any(v['id']==ident for v in entries):
        p.error('Source already registered; no files changed')
    entries.append(dict(id=ident,requested_topic=a.topic,requested_speaker=a.speaker,
        url=f'https://www.youtube.com/watch?v={ident}',status='pending'))
    path.write_text(json.dumps(entries,ensure_ascii=False,indent=2)+'\n')
    print(f'Added pending source: {ident}')
    print(f'Next: python3 scripts/prepare.py download --id={ident}')

if __name__=='__main__':main()
