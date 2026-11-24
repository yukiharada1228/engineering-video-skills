#!/usr/bin/env python3
"""Acquire local research inputs; no media or transcripts are published."""
import argparse, hashlib, json, pathlib, subprocess
ROOT = pathlib.Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['download', 'index', 'frames'])
    parser.add_argument('--id', action='append', help='Only these source IDs')
    args = parser.parse_args()
    videos = json.loads((ROOT / 'sources/videos.json').read_text())
    for video in videos:
        ident = video['id']
        if args.id and ident not in args.id:
            continue
        directory = ROOT / 'local/raw' / ident
        directory.mkdir(parents=True, exist_ok=True)
        if args.action == 'download':
            subprocess.run(['yt-dlp', '--continue', '--no-progress', '--write-info-json',
                '--write-auto-subs', '--sub-langs', 'ja-orig,ja', '--sub-format', 'json3',
                '-f', 'bv*[height<=480]+ba/b[height<=480]', '--merge-output-format', 'mp4',
                '-o', str(directory / '%(id)s.%(ext)s'), '--', video['url']], check=True)
        elif args.action == 'index':
            metadata = directory / f'{ident}.info.json'
            if not metadata.exists():
                raise SystemExit(f'Missing metadata: {ident}')
            info = json.loads(metadata.read_text())
            for key in ['title', 'duration', 'channel', 'upload_date']:
                video[key] = info.get(key)
            video['status'] = 'draft'
            subtitles = list(directory.glob('*.ja-orig.json3')) or list(directory.glob('*.ja.json3'))
            if subtitles:
                events = json.loads(subtitles[0].read_text()).get('events', [])
                lines = []
                for event in events:
                    value = ''.join(segment.get('utf8', '') for segment in event.get('segs', [])).strip().replace('\n', ' ')
                    if value:
                        lines.append(f"[{event['tStartMs'] // 1000:05d}] {value}")
                (directory / 'transcript.txt').write_text('\n'.join(lines) + '\n')
            media = directory / f'{ident}.mp4'
            if media.exists():
                probe = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries',
                    'format=duration', '-of', 'json', str(media)], text=True)
                details = json.loads(probe)
                duration = float(details['format']['duration'])
                if abs(duration - info['duration']) > 5:
                    raise SystemExit(f'Duration mismatch: {ident}: {duration}')
                report = {'id': ident, 'duration_seconds': duration,
                    'sha256': hashlib.file_digest(media.open('rb'), 'sha256').hexdigest(),
                    'method': 'Japanese automatic captions; sampled video frames',
                    'full_audiovisual_review': False}
                (directory / 'acquisition.json').write_text(json.dumps(report, indent=2) + '\n')
        else:
            media = directory / f'{ident}.mp4'
            if not media.exists():
                raise SystemExit(f'Missing merged media: {ident}')
            out = directory / 'frames'
            out.mkdir(exist_ok=True)
            # Frames every 60 seconds support navigation; this is NOT full viewing.
            subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-i', str(media),
                '-vf', 'fps=1/60,scale=640:-1', '-q:v', '3', str(out / '%04d.jpg'), '-y'], check=True)
    if args.action == 'index':
        (ROOT / 'sources/videos.json').write_text(json.dumps(videos, ensure_ascii=False, indent=2) + '\n')

if __name__ == '__main__':
    main()
