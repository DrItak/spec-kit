import unittest
from pathlib import Path
from src.specify_studio.services.markdown_parser import MarkdownParser
import tempfile
import os

class TestMarkdownParser(unittest.TestCase):
    def setUp(self):
        self.parser = MarkdownParser()

    def test_parse_tasks(self):
        content = """
### Phase 1
- [x] Task 1
- [ ] Task 2 [P]
"""
        with tempfile.NamedTemporaryFile(mode='w+', delete=False, encoding='utf-8') as tmp:
            tmp.write(content)
            tmp_path = Path(tmp.name)

        try:
            sections = self.parser.parse_tasks(tmp_path)
            self.assertEqual(len(sections), 1)
            self.assertEqual(sections[0]['title'], "Phase 1")
            self.assertEqual(len(sections[0]['tasks']), 2)
            self.assertTrue(sections[0]['tasks'][0]['done'])
            self.assertEqual(sections[0]['tasks'][0]['text'], "Task 1")
            self.assertFalse(sections[0]['tasks'][1]['done'])
            self.assertTrue(sections[0]['tasks'][1]['parallel'])
            self.assertEqual(sections[0]['tasks'][1]['text'], "Task 2")
        finally:
            if tmp_path.exists():
                tmp_path.unlink()

if __name__ == '__main__':
    unittest.main()
