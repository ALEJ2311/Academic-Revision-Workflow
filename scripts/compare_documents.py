"""Read-only, partial DOCX integrity checks. No document text in output."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
NUMBER = re.compile(r'\d+(?:[.,:/-]\d+)*\s*%?')
QUOTE = re.compile(r'«([^»]+)»|“([^”]+)”|"([^"\n]+)"')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def para_text(element):
    return ''.join(t.text or '' for t in element.iter(W + 't'))


def snapshot(path):
    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())
        root = ET.fromstring(z.read('word/document.xml'))
        paragraphs = [para_text(e) for e in root.iter(W + 'p')]
        text = '\n'.join(paragraphs)
        return {
            'number_tokens': Counter(s.strip() for s in NUMBER.findall(text)),
            'quoted_spans': Counter(next(s for s in match if s) for match in QUOTE.findall(text)),
            'structure_counts': {tag: sum(1 for _ in root.iter(W + tag))
                                 for tag in ('p', 'tbl', 'tr', 'tc', 'sectPr', 'drawing', 'footnoteReference', 'endnoteReference')},
            'table_text': [para_text(t) for t in root.iter(W + 'tbl')],
            'paragraph_styles': [e.findtext(W + 'pPr/' + W + 'pStyle') or (e.find(W + 'pPr/' + W + 'pStyle').get(W+'val', '') if e.find(W + 'pPr/' + W + 'pStyle') is not None else '') for e in root.iter(W+'p')],
            'protected_parts': {n: digest(z.read(n)) for n in names if n in {'word/styles.xml', 'word/numbering.xml', 'word/footnotes.xml', 'word/endnotes.xml', 'word/_rels/document.xml.rels'} or re.fullmatch(r'word/(header|footer)\d+\.xml', n)},
            'media': {n: digest(z.read(n)) for n in names if n.startswith('word/media/') and not n.endswith('/')},
        }


def compare(original, revised):
    a, b = snapshot(original), snapshot(revised)
    checks = {key: {'status': 'match' if a[key] == b[key] else 'review_required'} for key in a}
    return {'checks': checks, 'all_monitored_features_match': all(v['status'] == 'match' for v in checks.values()),
            'limitations': ['Partial main-document token and XML checks; not semantic equivalence.', 'No independent source verification, visual rendering, citation completeness or human approval.']}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('original', type=Path)
    parser.add_argument('revised', type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    try:
        if args.output and args.output.resolve() in {args.original.resolve(), args.revised.resolve()}:
            raise ValueError('Output must not replace input documents')
        report = compare(args.original, args.revised)
        result = json.dumps(report, indent=2, ensure_ascii=False)
        if args.output:
            args.output.write_text(result+'\n', encoding='utf-8')
        else:
            print(result)
        return 0 if report['all_monitored_features_match'] else 1
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, ET.ParseError) as exc:
        print(f'Input or processing error ({type(exc).__name__}).', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
