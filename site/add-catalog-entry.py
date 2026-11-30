"""Add the EPaper entry to an existing catalog without replacing other entries.

Usage: python site/add-catalog-entry.py <existing-root-index> <merged-index>
The catalog remains owned by the original website project.
"""
from pathlib import Path
import sys

source, output = map(Path, sys.argv[1:])
html = source.read_text(encoding='utf-8-sig')
if 'href="epaper-assistant/"' in html:
    raise SystemExit('The catalog already contains EPaper Assistant; review before updating.')
entry = '''            <li>
              <a class="software-card" href="epaper-assistant/">
                <img src="epaper-assistant/icon.png" width="52" height="52" alt="">
                <div>
                  <h2>电子纸助手</h2>
                  <p>管理电子纸 PDF · Windows 与 Mac 分版本下载</p>
                </div>
                <span class="card-arrow" aria-hidden="true">→</span>
              </a>
            </li>
'''
marker = '          </ul>'
if html.count(marker) != 1 or 'class="catalog"' not in html:
    raise SystemExit('Unrecognized catalog layout; merge the entry manually.')
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(html.replace(marker, entry + marker), encoding='utf-8')
