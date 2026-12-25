#!/usr/bin/env python3
"""1A regression guard: the taxonomy is defined once (universe.py) and every
copy that must exist for non-Python consumers (SKILL.md dict, daily_scan.sh
schedule) is byte-for-byte consistent with it. Also asserts 1A changed routing
only: same ticker set as v2.0-baseline, no overlaps, dynamic sources dedup.
Run: python3 pipeline/outcomes/test_universe.py"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline" / "tools"))
import universe as u  # noqa: E402

# 1. same static universe as v2.0-baseline, one primary group per ticker
v1 = {t for ts in u.V1_GROUPS.values() for t in ts}
added = {t for k in u.ADDED_AFTER_1A for t in u.PEER_GROUPS[k]}
assert u.static_universe() - added == v1, (u.static_universe() - added) ^ v1
assert not (added & v1), "a post-1A group re-routes a baseline ticker"
flat = [t for ts in u.PEER_GROUPS.values() for t in ts] + list(u.UNASSIGNED)
assert len(flat) == len(set(flat)), "ticker in two groups"
assert u.primary_group("8021.TW") is None and u.theme_tags("8021.TW") == ["pcb_consumables"]
assert u.primary_group("3443.TW") == "tw_asic" and u.v1_group("3443.TW") == "tw_probe"

# 2. dynamic-source dedup uses the same resolver (the SNDK bug)
assert u.in_static_universe("SNDK") and u.in_static_universe("nvda") and not u.in_static_universe("GOOGL")
assert set(u.NO_PEER_RANKING) == {"serenity", "tw_unassigned"}

# 3. every key scheduled exactly once; every schedule key resolvable
sched = [k for d in u.SCHEDULE.values() for k in d]
assert sorted(sched) == sorted(u.all_groups()), set(sched) ^ set(u.all_groups())
for k in sched:
    u.resolve(k)
for k in u.LEGACY_DIRS:
    assert k in u.all_groups()

# 4. SKILL.md's in-context dict == universe.py
skill = (ROOT / ".claude" / "skills" / "trading-scan" / "SKILL.md").read_text(encoding="utf-8")
block = re.search(r"```\nSECTORS = \{(.*?)\n\}\n```", skill, re.S).group(1)
ns = {}
exec("SECTORS = {" + block + "\n}", ns)  # noqa: S102 — our own file
want = dict(u.PEER_GROUPS); want[u.UNASSIGNED_KEY] = list(u.UNASSIGNED)
assert ns["SECTORS"] == want, {k for k in set(ns["SECTORS"]) | set(want) if ns["SECTORS"].get(k) != want.get(k)}

# 5. daily_scan.sh DAY_SECTORS == universe.SCHEDULE
sh = (ROOT / "pipeline" / "tools" / "daily_scan.sh").read_text(encoding="utf-8")
days = re.findall(r'^\s+"([^"]*)"\s+#', sh[sh.index("DAY_SECTORS=("):sh.index("\n)\n", sh.index("DAY_SECTORS=("))], re.M)
assert [d.split() for d in days[1:]] == [u.SCHEDULE[i] for i in range(1, 8)], days

# 5b. SKILL.md schedule table == universe.SCHEDULE; model table and agent frontmatter agree
rows = re.findall(r"^\| \w{3} \| (\d) \| `([^`]+)` \|", skill, re.M)
assert {int(d): k.split() for d, k in rows} == u.SCHEDULE, rows
tiers = {a.strip().split(" ")[0]: m for m, names in re.findall(r"^\| `(haiku|sonnet|opus|fable)` \| [\w-]+ \| (.+) \|$", skill, re.M)
         for a in re.sub(r"\([^)]*\)", "", names).split(",")}
front = {f.stem: re.search(r"^model: (\w+)$", f.read_text(encoding="utf-8"), re.M).group(1)
         for f in (ROOT / ".claude" / "agents" / "trading").glob("*.md")}
assert tiers == front, set(tiers.items()) ^ set(front.items())

# 6. cadence: the v1 -> v2 per-ticker scan-day diff is exactly SCHEDULE_MOVES
v1g = dict(u.V1_GROUPS); v1g["serenity"] = []
moves = {t: {"v1_dow": u.schedule_dow(t, u.V1_SCHEDULE, v1g), "v2_dow": u.schedule_dow(t)}
         for t in u.static_universe() - added if u.schedule_dow(t, u.V1_SCHEDULE, v1g) != u.schedule_dow(t)}
assert moves == u.SCHEDULE_MOVES, moves

# 7. Phase 5 agents exist; watchlist-digest forbids ranking
agents = ROOT / ".claude" / "agents" / "trading"
assert (agents / "sector-comparator.md").exists() and (agents / "watchlist-digest.md").exists()
assert "watchlist-digest" in skill and "tw_unassigned" in skill
print("ok")
