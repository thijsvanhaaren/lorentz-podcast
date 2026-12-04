"""Genereert agenda.ics uit dates.json. Gebruik: python3 build_calendar.py"""
import json
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo
TZ = ZoneInfo('Europe/Amsterdam'); UTC = ZoneInfo('UTC')
def esc(s): return s.replace('\\', '\\\\').replace(';', r'\;').replace(',', r'\,').replace('\n', r'\n')
def fold(line):
    b = line.encode(); out = []
    while len(b) > 75:
        cut = 75 if not out else 74
        while (b[cut] & 0xC0) == 0x80: cut -= 1   # niet midden in een UTF-8-teken knippen
        out.append(b[:cut].decode()); b = b[cut:]
    out.append(b.decode())
    return '\r\n '.join(out)
def utc(d, hm):
    h, m = map(int, hm.split(':'))
    dt = datetime.combine(d, datetime.min.time(), TZ) + timedelta(hours=h, minutes=m)
    return dt.astimezone(UTC).strftime('%Y%m%dT%H%M%SZ')
stamp = datetime.now(UTC).strftime('%Y%m%dT%H%M%SZ')
L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//lorentz-podcast//agenda//NL', 'CALSCALE:GREGORIAN',
     'X-WR-CALNAME:Lorentz Lyceum', 'X-WR-TIMEZONE:Europe/Amsterdam', 'REFRESH-INTERVAL;VALUE=DURATION:PT12H']
evs = json.load(open('dates.json'))
for e in sorted(evs, key=lambda e: e['date']):
    d = date.fromisoformat(e['date'])
    L += ['BEGIN:VEVENT', f"UID:{e['id']}@lorentz-podcast", f'DTSTAMP:{stamp}']
    if 'start' in e:
        L += [f"DTSTART:{utc(d, e['start'])}", f"DTEND:{utc(d, e.get('stop', e['start']))}"]
    else:
        end = date.fromisoformat(e.get('end', e['date'])) + timedelta(days=1)
        L += [f"DTSTART;VALUE=DATE:{d:%Y%m%d}", f"DTEND;VALUE=DATE:{end:%Y%m%d}", 'TRANSP:TRANSPARENT']
    L.append(f"SUMMARY:{esc(e['title'])}")
    desc = (e.get('description', '') + f"\n\nBron: Nieuwsupdate {e['source']}").strip()
    L.append(f"DESCRIPTION:{esc(desc)}")
    if e.get('location'): L.append(f"LOCATION:{esc(e['location'])}")
    L.append('END:VEVENT')
L.append('END:VCALENDAR')
open('agenda.ics', 'w', newline='').write('\r\n'.join(fold(l) for l in L) + '\r\n')
print('agenda.ics:', len(evs), 'afspraken')
