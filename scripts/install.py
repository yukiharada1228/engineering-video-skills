#!/usr/bin/env python3
"""Install self-contained skills, refusing to overwrite existing directories."""
import argparse, os, pathlib, shutil, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--target', type=pathlib.Path, default=pathlib.Path(os.environ.get('CODEX_HOME', str(pathlib.Path.home() / '.codex'))) / 'skills')
    parser.add_argument('--skill', action='append', help='Select skill folder; repeatable')
    parser.add_argument('--allow-drafts', action='store_true', help='Acknowledge draft content and incomplete coverage')
    parser.add_argument('--list', action='store_true')
    args = parser.parse_args()
    available = {p.name: p for p in (ROOT / 'skills').iterdir() if p.is_dir() and (p / 'SKILL.md').is_file()}
    if args.list:
        print('\n'.join(sorted(available)))
        return
    if not args.allow_drafts:
        parser.error('These skills are drafts: content validation and source coverage are incomplete. Pass --allow-drafts to install knowingly.')
    names = args.skill or sorted(available)
    if len(names) != len(set(names)):
        parser.error('Duplicate skill selection')
    unknown = set(names) - available.keys()
    if unknown:
        parser.error(f'Unknown skills: {sorted(unknown)}')
    target = args.target.expanduser().resolve()
    # Preflight the entire batch before writing any skill.
    for name in names:
        if (target / name).exists() or (target / name).is_symlink():
            parser.error(f'Already exists; no files changed: {target / name}')
    target.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.video-skills-', dir=target) as stage:
        staging = pathlib.Path(stage)
        for name in names:
            shutil.copytree(available[name], staging / name)
        for name in names:
            shutil.move(str(staging / name), str(target / name))
            print(target / name)

if __name__ == '__main__':
    main()
