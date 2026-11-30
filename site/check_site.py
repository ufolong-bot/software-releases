"""Verify internal links, resources, anchors and the requested platform matrix."""
from html.parser import HTMLParser
from urllib.parse import urlsplit, urljoin, unquote
from zipfile import ZipFile
import sys

class Page(HTMLParser):
    def __init__(self, data):
        super().__init__()
        self.refs, self.ids = [], set()
        self.feed(data.decode('utf-8-sig'))
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get('id'):
            assert attrs['id'] not in self.ids, attrs['id']
            self.ids.add(attrs['id'])
        for key in ('href', 'src'):
            if attrs.get(key):
                self.refs.append(attrs[key])

with ZipFile(sys.argv[1]) as archive:
    files = {n: archive.read(n) for n in archive.namelist() if not n.endswith('/')}
    pages = {n: Page(data) for n, data in files.items() if n.endswith('.html')}
    count = 0
    for name, page in pages.items():
        for ref in page.refs:
            url = urlsplit(urljoin('https://software.piano.com.cn/' + name, ref))
            if url.netloc != 'software.piano.com.cn':
                continue
            path = unquote(url.path.lstrip('/'))
            if not path or path.endswith('/'):
                path += 'index.html'
            assert path in files, (name, ref, 'missing file')
            if url.fragment:
                assert path in pages and unquote(url.fragment) in pages[path].ids, (name, ref, 'missing anchor')
            count += 1
    assert {'windows', 'mac', 'ios', 'android', 'harmony'} <= pages['epaper-assistant/download.html'].ids
    assert {'ios', 'android', 'harmony'} <= pages['synco/download.html'].ids
    for product in ('epaper-assistant', 'synco'):
        assert not {'windows', 'mac', 'ios', 'android', 'harmony'} & pages[f'{product}/index.html'].ids
        for suffix in ('index.html', 'download.html', 'guide.html', 'copyright.html'):
            assert f'{product}/{suffix}' in pages
    print(f'PASS: {len(pages)} HTML pages, {count} internal references, platform positions and all guides/copyright pages.')
