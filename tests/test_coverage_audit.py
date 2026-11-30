"""Reviewed inputs need installable provenance, not merely downloaded files."""
import hashlib
import importlib.util
import json
import pathlib
import tempfile
import unittest
spec = importlib.util.spec_from_file_location('coverage_audit', pathlib.Path(__file__).resolve().parents[1] / 'scripts/coverage_audit.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class CoverageTests(unittest.TestCase):
    def fixture(self, root):
        for directory in ['sources/notes', 'skills/example/references', 'local/raw/abcdefghijk']:
            (root / directory).mkdir(parents=True)
        raw = b'[00000] hello\n'
        video = {'id': 'abcdefghijk', 'duration': 10, 'playlist_ids': ['one', 'two'], 'review': {'caption_analysis': 'reviewed', 'caption_review_range_seconds': [0, 0], 'reviewed_on': '2026-12-01', 'caption_transcript_sha256': hashlib.sha256(raw).hexdigest()}}
        (root / 'sources/videos.json').write_text(json.dumps([video]))
        (root / 'sources/playlists.json').write_text(json.dumps([{'entries': [{'id': video['id']}]}]*2))
        note = 'https://www.youtube.com/watch?v=abcdefghijk&t=0s'
        (root / 'sources/notes/abcdefghijk.md').write_text(note)
        (root / 'skills/example/references/abcdefghijk.md').write_text(note)
        (root / 'skills/example/SKILL.md').write_text('[source](references/abcdefghijk.md)')
        d = root / 'local/raw/abcdefghijk'
        (d / 'transcript.txt').write_bytes(raw)
        (d / 'abcdefghijk.info.json').write_text('{}')
        (d / 'abcdefghijk.mp4').write_bytes(b'fixture-presence-only')
        (d / 'abcdefghijk.ja-orig.json3').write_text(json.dumps({'events': [{'tStartMs': 0, 'segs': [{'utf8': 'hello'}]}]}))

    def test_deduplicates_and_requires_reachable_reference(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp); self.fixture(root)
            report, *_ = module.audit(root, local=True)
            self.assertFalse(report['errors'])
            self.assertEqual((report['entries'], report['unique'], report['covered']), (2, 1, 1))
            (root / 'skills/example/SKILL.md').write_text('No linked source')
            self.assertTrue(module.audit(root)[0]['errors'])

    def test_detects_changed_local_input_and_bundled_notes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp); self.fixture(root)
            (root / 'local/raw/abcdefghijk/transcript.txt').write_text('[00005] changed\n')
            (root / 'skills/example/references/abcdefghijk.md').write_text('https://www.youtube.com/watch?v=abcdefghijk changed')
            errors = module.audit(root, local=True)[0]['errors']
            self.assertTrue(any('hash mismatch' in e for e in errors))
            self.assertTrue(any('reconstruction' in e for e in errors))
            self.assertTrue(any('differs from canonical' in e for e in errors))

    def test_detects_uncovered_start_of_captions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp); self.fixture(root)
            path = root / 'sources/videos.json'
            videos = json.loads(path.read_text())
            videos[0]['review']['caption_review_range_seconds'] = [2, 9]
            path.write_text(json.dumps(videos))
            self.assertTrue(any('first caption' in e for e in module.audit(root, local=True)[0]['errors']))

if __name__ == '__main__':
    unittest.main()
