import re
import sys
import urllib.request

from klaudeus.core.hook.event import HookEventName

URL = "https://code.claude.com/docs/en/hooks.md"

request = urllib.request.Request(URL, headers={"User-Agent": "klaudeus"})
page = urllib.request.urlopen(request, timeout=30).read().decode()
table = page.split("| Event | When it fires |")[1].split("\n\n")[0]
published = set(re.findall(r"^\| `(\w+)` \|", table, re.MULTILINE))
declared = {event_name.value for event_name in HookEventName}

if published != declared:
    sys.exit(
        f"HookEventName diverges from {URL}\n"
        f"missing: {sorted(published - declared)}\n"
        f"obsolete: {sorted(declared - published)}"
    )
