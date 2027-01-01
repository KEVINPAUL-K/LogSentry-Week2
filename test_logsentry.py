import tempfile
import unittest
from pathlib import Path
from logsentry import parse_log


class ParserTests(unittest.TestCase):
    def test_sample_counts(self):
        records, total, malformed = parse_log(Path(__file__).with_name("sample_auth.log"))
        self.assertEqual((total, malformed, len(records)), (51, 1, 50))
        self.assertEqual(sum(r['status'] == 'SUCCESS' for r in records), 37)
        self.assertEqual(sum(r['status'] == 'FAILED' for r in records), 13)
        self.assertEqual(set(records[0]), {'timestamp', 'username', 'ip', 'status'})

    def test_bad_lines(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'test.log'
            path.write_text('bad line\n\n', encoding='utf-8')
            self.assertEqual(parse_log(path), ([], 2, 2))


if __name__ == '__main__':
    unittest.main()
