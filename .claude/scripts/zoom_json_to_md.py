"""Convert a Zoom connector get_recording_resource JSON result into a plain transcript file.

Usage: python zoom_json_to_md.py IN.json OUT.md "Title" "uuid" "topic" "recorded"
Writes lines as `HH:MM:SS Speaker: text`, merging consecutive lines by the same speaker.
Text is copied verbatim. Use it when the recording's VTT file cannot be downloaded
but a Zoom connector can return the transcript as JSON. Write OUT.md into raw/.
"""
import datetime
import json
import sys

src, out, title, uuid, topic, recorded = sys.argv[1:7]
data = json.load(open(src, encoding="utf-8"))
lines, last = [], None
for t in data.get("transcripts", []):
    for e in t.get("timeline", []):
        who = e.get("display_name", "?")
        ts = e.get("ts", "")[:8]
        txt = e.get("text", "").strip()
        if who == last and lines:
            lines[-1] += " " + txt
        else:
            lines.append(f"{ts} {who}: {txt}")
            last = who
today = datetime.date.today().isoformat()
head = (
    f'---\ntitle: "{title}"\nsource: Zoom cloud recording, meeting UUID {uuid}, topic "{topic}"\n'
    f"recorded: {recorded}\nretrieved: {today} via Zoom connector get_recording_resource; "
    "consecutive lines by one speaker merged, text verbatim\n---\n\n"
)
open(out, "w", encoding="utf-8").write(head + "\n".join(lines) + "\n")
print(out, len(lines), "turns", sum(len(l.split()) for l in lines), "words")
