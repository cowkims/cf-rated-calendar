import re
import sys
import urllib.request

SRC = "https://calendar.google.com/calendar/ical/k23j233gtcvau7a8ulk2p360m4%40group.calendar.google.com/public/basic.ics"

raw = urllib.request.urlopen(SRC, timeout=60).read().decode("utf-8")
head, _, rest = raw.partition("BEGIN:VEVENT")
events = re.findall(r"BEGIN:VEVENT\r?\n.*?END:VEVENT\r?\n", "BEGIN:VEVENT" + rest, re.S)
tail = raw[raw.rindex("END:VEVENT") + len("END:VEVENT"):].lstrip("\r\n")

def rated(ev):
    m = re.search(r"^DESCRIPTION:(.*?)\r?\n(?! )", re.sub(r"\r?\n ", "", ev), re.M | re.S)
    return bool(m) and "\\nRated\\n" in m.group(1)

kept = [e for e in events if rated(e)]
head = re.sub(r"X-WR-CALNAME:.*", "X-WR-CALNAME:Codeforces (Rated)", head)
sys.stdout.write(head + "".join(kept) + tail)
print(f"kept {len(kept)}/{len(events)} events", file=sys.stderr)
