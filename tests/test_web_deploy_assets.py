"""Pages receives committed web files, not ignored local browser dependencies."""
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

from arena.config import REPO_ROOT


class EntryAssets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls=[]

    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        if tag=='script' and attrs.get('src'):
            self.urls.append(attrs['src'])
        elif tag=='link' and attrs.get('rel')=='stylesheet' and attrs.get('href'):
            self.urls.append(attrs['href'])


def test_entry_assets_are_available_to_pages_checkout():
    files=subprocess.check_output(
        ['git','ls-files','-z','--cached','--others','--exclude-standard','--','web'],
        cwd=REPO_ROOT,
    ).decode().split('\0')
    # Include new candidate files so this guard also works before staging a change.
    available={Path(name) for name in files if name}
    parser=EntryAssets()
    parser.feed((REPO_ROOT/'web/index.html').read_text())
    local=[]
    for url in parser.urls:
        parts=urlsplit(url)
        if not parts.scheme and not parts.netloc:
            local.append(Path('web')/unquote(parts.path))
    for path in local:
        assert path in available and (REPO_ROOT/path).is_file(), f'Unpublished entry asset: {path}'
    for path in (REPO_ROOT/'web/css').glob('*.css'):
        for url in re.findall(r'url\(\s*[\"\']?([^\)\"\']+)',path.read_text()):
            parts=urlsplit(url.strip())
            if parts.scheme or parts.netloc or not parts.path:
                continue
            asset=(path.parent/unquote(parts.path)).resolve().relative_to(REPO_ROOT)
            assert asset in available and (REPO_ROOT/asset).is_file(), f'Unpublished stylesheet asset: {asset}'
