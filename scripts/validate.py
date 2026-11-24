#!/usr/bin/env python3
"""Check distributable skills and their source provenance without local media."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[1]

def main():
    videos = json.loads((ROOT / 'sources/videos.json').read_text())
    ids = {v['id'] for v in videos}
    assert len(ids) == len(videos), 'Duplicate source ID'
    playlists_path = ROOT / 'sources/playlists.json'
    if playlists_path.exists():
        playlists = json.loads(playlists_path.read_text())
        assert len({p['id'] for p in playlists}) == len(playlists), 'Duplicate playlist ID'
        by_id = {v['id']: v for v in videos}
        for playlist in playlists:
            assert playlist['url'] == f"https://www.youtube.com/playlist?list={playlist['id']}", playlist['id']
            for entry in playlist['entries']:
                ident = entry['id']
                assert re.fullmatch(r'[A-Za-z0-9_-]{11}', ident), ident
                assert ident in by_id, ('Unregistered playlist entry', ident)
                assert playlist['id'] in by_id[ident].get('playlist_ids', []), ('Missing membership', ident)
        for video in videos:
            if video.get('review', {}).get('caption_analysis') == 'reviewed':
                note = ROOT / 'sources/notes' / f"{video['id']}.md"
                assert note.is_file(), ('Reviewed without notes', video['id'])
    count = 0
    for path in sorted((ROOT / 'skills').glob('*/SKILL.md')):
        content = path.read_text()
        assert content.startswith('---\n'), path
        front = content.split('---', 2)[1]
        assert f'name: {path.parent.name}' in front, path
        assert re.search(r'^description: .+', front, re.M), path
        assert 'DRAFT' in content, path
        for target in re.findall(r'\]\(([^)]+)\)', content):
            if '://' not in target:
                assert (path.parent / target.split('#')[0]).is_file(), (path, target)
        refs = list((path.parent / 'references').glob('*.md'))
        assert refs, path
        for ref in refs:
            text = ref.read_text()
            matches = re.findall(r'youtube\.com/watch\?v=([\w-]{11})&t=(\d+)s', text)
            assert matches, ref
            for ident, second in matches:
                assert ident in ids, (ref, ident)
                duration = next(v['duration'] for v in videos if v['id'] == ident)
                assert 0 <= int(second) < duration, (ref, second)
        count += 1
    assert count, 'No skills'
    forbidden = {'.mp4', '.webm', '.json3', '.vtt', '.srt'}
    for path in ROOT.rglob('*'):
        if any(part in {'local', '.git', '.venv'} for part in path.relative_to(ROOT).parts):
            continue
        assert path.suffix not in forbidden, path
    print(f'OK: {count} skills, {len(videos)} sources; references resolve; no raw media in distribution')

if __name__ == '__main__':
    main()
