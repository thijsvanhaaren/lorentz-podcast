"""Genereert feed.xml uit episodes.json + episodes/*.mp3. Gebruik: python3 build_feed.py <BASE_URL>"""
import json, os, sys, subprocess, hashlib
from email.utils import format_datetime
from datetime import datetime
from xml.sax.saxutils import escape
from html import escape as h
base = sys.argv[1].rstrip('/')
eps = json.load(open('episodes.json'))
items = []
for e in sorted(eps, key=lambda e: e['date'], reverse=True):
    f = f"episodes/{e['id']}.mp3"
    size = os.path.getsize(f)
    ver = hashlib.md5(open(f,'rb').read()).hexdigest()[:8]  # nieuwe URL bij nieuwe audio, zodat apps niet de oude cache gebruiken
    dur = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).decode())
    d = format_datetime(datetime.fromisoformat(e['date']))
    acts, links = e.get('actions', []), e.get('links', [])
    txt = e['summary']
    if acts: txt += '\n\nTe doen:\n' + '\n'.join('- ' + a for a in acts)
    if links: txt += '\n\nLinks:\n' + '\n'.join(f"- {l['label']}: {l['url']}" for l in links)
    html = f"<p>{h(e['summary'])}</p>"
    if acts: html += '<p><b>Te doen</b></p><ul>' + ''.join(f'<li>{h(a)}</li>' for a in acts) + '</ul>'
    if links: html += '<p><b>Links</b></p><ul>' + ''.join(f'<li><a href="{h(l["url"])}">{h(l["label"])}</a></li>' for l in links) + '</ul>'
    items.append(f"""  <item>
    <title>{escape(e['title'])}</title>
    <description>{escape(txt)}</description>
    <content:encoded><![CDATA[{html}]]></content:encoded>
    <guid isPermaLink="false">lorentz-{e['id']}</guid>
    <pubDate>{d}</pubDate>
    <enclosure url="{base}/{f}?v={ver}" length="{size}" type="audio/mpeg"/>
    <itunes:duration>{int(dur)}</itunes:duration>
  </item>""")
feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:content="http://purl.org/rss/1.0/modules/content/">
<channel>
  <title>Lorentz Lyceum Nieuwsupdate</title>
  <link>{base}/</link>
  <language>nl</language>
  <description>Wekelijkse nieuwsupdate van het Lorentz Lyceum, voorgelezen. Privéfeed.</description>
  <itunes:author>Lorentz Lyceum (voorgelezen)</itunes:author>
  <itunes:image href="{base}/cover.png"/>
  <itunes:block>Yes</itunes:block>
  <itunes:explicit>false</itunes:explicit>
{chr(10).join(items)}
</channel>
</rss>
"""
open('feed.xml','w').write(feed)
print('feed.xml:', len(items), 'afleveringen')
