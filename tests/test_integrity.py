import tempfile
import unittest
from pathlib import Path
from xml.sax.saxutils import escape
from zipfile import ZipFile
from scripts.compare_documents import compare


def fixture(path, text, media=b'fictional media', table='fixed'):
    # Minimal synthetic XML package for unit tests; not a complete Word file.
    xml = f'<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>{escape(text)}</w:t></w:r></w:p><w:tbl><w:tr><w:tc><w:p><w:r><w:t>{escape(table)}</w:t></w:r></w:p></w:tc></w:tr></w:tbl></w:body></w:document>'
    with ZipFile(path, 'w') as z:
        z.writestr('word/document.xml', xml)
        z.writestr('word/media/example.bin', media)


class IntegrityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.a = Path(self.temp.name) / 'a.docx'
        self.b = Path(self.temp.name) / 'b.docx'
        fixture(self.a, 'Se registraron 20 casos. «Texto citado».')

    def test_conservative_change(self):
        fixture(self.b, 'Se encontraron 20 casos. «Texto citado».')
        self.assertTrue(compare(self.a, self.b)['all_monitored_features_match'])

    def test_number_change(self):
        fixture(self.b, 'Se registraron 21 casos. «Texto citado».')
        self.assertEqual(compare(self.a, self.b)['checks']['number_tokens']['status'], 'review_required')

    def test_quote_change(self):
        fixture(self.b, 'Se registraron 20 casos. «Texto cambiado».')
        self.assertEqual(compare(self.a, self.b)['checks']['quoted_spans']['status'], 'review_required')

    def test_table_change(self):
        fixture(self.b, 'Se registraron 20 casos. «Texto citado».', table='changed')
        self.assertEqual(compare(self.a, self.b)['checks']['table_text']['status'], 'review_required')

    def test_media_change(self):
        fixture(self.b, 'Se registraron 20 casos. «Texto citado».', media=b'other')
        self.assertEqual(compare(self.a, self.b)['checks']['media']['status'], 'review_required')

if __name__ == '__main__':
    unittest.main()
