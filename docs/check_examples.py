"""Compare the tables and counts in the pages with gen_cache.py and the model folders."""
import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUFFIXES = (("domain_engine", "_domain"), ("stem", "_stemmer"), ("cast_to_ascii", "_normalized"))
FILE_SHAPES = re.compile(r"(\.hash|\.intent\.net|\.intent\.ids|\.pos|\.pos\..+\.[lr]\.(net|ids))$")
errors = []


def check(what, documented, actual):
    print(f"compared {what}")
    if documented != actual:
        errors.append(f"{what}: pages say {documented!r}, repository says {actual!r}")


def page(name):
    return (ROOT / name).read_text(encoding="utf-8")


def rows(text, header):
    """Cells of the table whose header row starts with ``header``."""
    lines = text[text.index(header):].splitlines()[2:]
    out = []
    for line in lines:
        if not line.startswith("|"):
            break
        out.append([c.strip().strip("`") for c in line.strip("|").split("|")])
    return out


tree = ast.parse(page("gen_cache.py"))
opts, langs, clearing, setting = [], [], [], []
for node in ast.walk(tree):
    if isinstance(node, ast.Assign):
        target = ast.unparse(node.targets[0])
        if target == "opts":
            opts = ast.literal_eval(node.value)
        elif target == "Configuration()['secondary_langs']":
            langs = ast.literal_eval(node.value)
    elif isinstance(node, ast.Call) and ast.unparse(node.func) == "bus.on":
        topic, handler = node.args[0].value, ast.unparse(node.args[1])
        if handler == "handle_notdone":
            clearing.append(topic)
        elif handler == "handle_done":
            setting.append(topic)

folders = {d.name: sorted(s.name for s in d.iterdir() if s.is_dir())
           for d in ROOT.glob("intent_cache*") if d.is_dir()}
expected = {"intent_cache" + "".join(s for k, s in SUFFIXES if o[k]): o for o in opts}
check("folders on disk against the profiles of gen_cache.py", sorted(expected), sorted(folders))
check("languages on disk against gen_cache.py", sorted(langs),
      sorted({lang for subs in folders.values() for lang in subs}))

layout = page("docs/cache-layout.md")
table = {r[0]: r[1:] for r in rows(layout, "| Folder |")}
check("folder table", table,
      {name: [str(o[k]).lower() for k, _ in SUFFIXES] + [str(len(folders.get(name, [])))]
       for name, o in expected.items()})

table = dict(rows(layout, "| Language |"))
listed = set(table) | set(langs)
check("language table", table,
      {lang: f"{sum(lang in subs for subs in folders.values())} of {len(folders)}" for lang in listed})

partial = {name: subs for name, subs in folders.items() if len(subs) < len(langs)}
sentence = re.search(r"The folder `(\w+)` has models only for (.+)\.\n", layout)
check("partial folder sentence", {sentence[1]: sorted(re.findall(r"`([\w-]+)`", sentence[2]))}, partial)

# The first profile of gen_cache.py holds the default settings.
check("settings table", rows(page("docs/use-the-cache.md"), "| Setting |"),
      [[k, str(opts[0][k]).lower(), s] for k, s in SUFFIXES])

for name in ("README.md", "docs/index.md"):
    text = page(name).replace("*", "")
    found = re.search(r"(\d+) languages in (\d+) folders", text)
    check(f"counts in {name}", (int(found[1]), int(found[2])), (len(langs), len(folders)))
found = re.search(r"One of the folders has only (\d+) languages", page("README.md"))
check("partial folder count in README.md", [int(found[1])], [len(s) for s in partial.values()])

build = page("docs/build-the-cache.md")
found = re.search(r"There are (\d+) profiles", build)
check("profile count", int(found[1]), len(opts))
block = build[build.index("These messages clear the flag:"):build.index("The script reads the flag")]
check("messages that clear the flag", re.findall(r"^- `([^`]+)`", block, re.M), clearing)
check("message that sets the flag", re.findall(r"The message `([^`]+)` sets the flag", build), setting)

files = [f.name for d in folders for f in (ROOT / d).rglob("*") if f.is_file()]
check(f"file shapes of {len(files)} model files", [], [f for f in files if not FILE_SHAPES.search(f)][:5])
names = set(re.findall(r"`((?:skill-ovos|ovos-skill)-[\w-]+\.openvoiceos)(?::[\w.-]+)?`", layout))
on_disk = {f.split(":")[0] for f in files}
check("skill identifiers named in the pages", sorted(names), sorted(names & on_disk))

for error in errors:
    print("DIFF", error)
sys.exit(1 if errors else 0)
