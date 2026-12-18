import json
import re
from pathlib import Path
import sys

s = json.loads(Path("project-status.json").read_text())
phases = ["A","B","C","D","E","E+","F","G","H"]
assert s["completed"] == phases[:len(s["completed"])]
assert s["current"] in phases or s["current"] == "Complete"
assert re.fullmatch(r"(?:[0-9a-f]{40}|[A-Z](?:\+)?[0-9]{2})", s["checkpoint"])
assert s["productionValidation"] in ["pending","passed"]
start = "<!-- project-status:start -->"
end = "<!-- project-status:end -->"
for name in ["README.md","README.mm.md","ROADMAP.md"]:
    p = Path(name)
    old = p.read_text(encoding="utf-8")
    my = name == "README.mm.md"
    lines = [
        start,
        "### " + ("လက်ရှိ Project အခြေအနေ" if my else "Current project status"),
        "",
        ("ပြီးစီးသော Checkpoints: " if my else "Completed checkpoints: ") + ", ".join(s["completed"]),
        "",
        ("လက်ရှိအဆင့်: " if my else "Current step: ") + s["step"] + " — " + s["title"],
        "",
        ("နောက်ဆုံး local checkpoint: " if my else "Latest local checkpoint: ") + "`" + s["checkpoint"] + "`" + (f" · schema v{s['schema']}" if "schema" in s else ""),
        "",
        "Production validation: " + s["productionValidation"] + " · " + s["updated"],
        "",
        end,
    ]
    block = "\n".join(lines)
    if start not in old or end not in old:
        raise SystemExit("Missing status markers: " + name)
    new = re.sub(re.escape(start) + r".*?" + re.escape(end), lambda _: block, old, count=1, flags=re.S)
    if "--check" in sys.argv:
        if new != old:
            raise SystemExit("Status out of sync: " + name)
    else:
        p.write_text(new, encoding="utf-8")
