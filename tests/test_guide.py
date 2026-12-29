from pathlib import Path
import re
import unittest
from unittest.mock import patch
from tools.practice import CASES, play

ROOT = Path(__file__).resolve().parents[1]


class Guide(unittest.TestCase):
    def test_internal_links(self):
        for path in ROOT.rglob('*.md'):
            for url in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf8')):
                if url.startswith(('https:', 'mailto:')):
                    continue
                file, _, anchor = url.partition('#')
                target = (path.parent / file if file else path).resolve()
                self.assertTrue(target.is_file() and ROOT in target.parents, (path, url))
                if anchor:
                    data = target.read_text(encoding='utf8')
                    self.assertTrue(f'id="{anchor}"' in data or
                                    re.search(r'^#+ ' + re.escape(anchor) + '$', data, re.M),
                                    (path, url))

    def test_catalog(self):
        page = (ROOT / 'catalog/README.md').read_text(encoding='utf8')
        urls = re.findall(r'^- \[.*?\((https://github.com/[^)]+)\)', page, re.M)
        self.assertEqual(len(set(x.lower() for x in urls)), len(urls))
        self.assertIn(f'{len(urls)} 个上游项目', page)
        self.assertIn(str(len(re.findall('^## [0-9]', page, re.M)))+' 个领域', page)

    def test_practice(self):
        for key, (_, choices, answer, _) in CASES.items():
            for i in range(1, len(choices)+1):
                with patch('builtins.input', return_value=str(i)), patch('builtins.print') as out:
                    play(key)
                    self.assertEqual('判断正确。' in str(out.call_args_list), str(i) == answer)
