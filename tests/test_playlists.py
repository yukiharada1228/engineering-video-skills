"""Provenance must survive deduplication and acquisition merges."""
import copy
import importlib.util
import json
import pathlib
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('playlists', pathlib.Path(__file__).resolve().parents[1] / 'scripts/playlists.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class ProvenanceTests(unittest.TestCase):
    def test_duplicate_membership_preserves_review_and_is_idempotent(self):
        video = {'id': 'abcdefghijk', 'title': 'Reviewed title', 'review': {'caption_analysis': 'reviewed'}}
        playlists = [{'id': p, 'requested_topic': p, 'entries': [{'id': video['id'], 'title': 'Flat title'}]} for p in ['one', 'two']]
        videos = module.register(playlists, [video])
        snapshot = copy.deepcopy(videos)
        self.assertEqual(module.register(playlists, videos), snapshot)
        self.assertEqual(len(videos), 1)
        self.assertEqual(videos[0]['playlist_ids'], ['one', 'two'])
        self.assertEqual(videos[0]['title'], 'Reviewed title')
        self.assertEqual(videos[0]['review']['caption_analysis'], 'reviewed')

    def test_acquisition_does_not_imply_review(self):
        with tempfile.TemporaryDirectory() as temp:
            old_root = module.ROOT
            try:
                module.ROOT = pathlib.Path(temp)
                directory = module.ROOT / 'local/raw/abcdefghijk'
                directory.mkdir(parents=True)
                (directory / 'intake.json').write_text(json.dumps({'metadata': True, 'captions_downloaded': True, 'media_downloaded': True, 'returncode': 0}))
                videos = [{'id': 'abcdefghijk', 'playlist_ids': ['one'], 'review': {'caption_analysis': 'pending', 'full_audiovisual_review': False}}]
                review = module.merge(videos)[0]['review']
                self.assertTrue(review['media_downloaded'])
                self.assertEqual(review['caption_analysis'], 'pending')
                self.assertFalse(review['full_audiovisual_review'])
            finally:
                module.ROOT = old_root

if __name__ == '__main__':
    unittest.main()
