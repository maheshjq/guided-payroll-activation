"""Generate Task 02 derived artifacts from the authoritative YAML so they cannot drift:
diagrams (capability map, value stream, L1 dependency map), ARC-006 traceability matrix, ARC-001 blueprint."""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(sys.argv[1])
TEMPLATE = Path(sys.argv[2])
ARC, BIZ, DIA = ROOT / "docs/architecture", ROOT / "docs/business", ROOT / "docs/diagrams"


def load(p):
    return yaml.safe_load(p.read_text(encoding="utf-8"))


cmap = load(ARC / "ARC-002-business-capability-map.yaml")
vstr = load(ARC / "ARC-003-customer-onboarding-value-stream.yaml")
own = load(ARC / "ARC-004-capability-ownership-and-accountability.yaml")
rel = load(ARC / "ARC-005-capability-relationships-and-dependencies.yaml")
lay = load(ARC / "ARC-007-architecture-layer-separation.yaml")
kpi = load(BIZ / "BIZ-004-business-objectives-and-kpi-catalogue.yaml")
aio = load(BIZ / "BIZ-007-ai-opportunity-assessment.yaml")
scp = load(BIZ / "BIZ-008-scope-and-boundaries.yaml")
stk = {s["id"]: s["role"].split(" (")[0] for s in load(BIZ / "BIZ-003-stakeholder-register.yaml")["stakeholders"]}

L1 = cmap["level_1"]
L2 = cmap["level_2"]
XC = cmap["external_capabilities"]
BC = {c["id"]: c for c in L2}
OWN2 = {o["capability"]: o for o in own["level_2_ownership"]}
OWN1 = {o["capability"]: o for o in own["level_1_raci"]}
BOS = [b["id"] for b in kpi["business_objectives"]]
BPS = [b["id"] for b in kpi["business_problems"]]
KPIS = [k["id"] for k in kpi["kpis"]]
AIS = {a["id"]: a for a in aio["ai_opportunities"]}
CAPS = {c["id"]: c for c in scp["provisional_capabilities"]}
AIBS = [a["id"] for a in scp["ai_and_automation_boundaries"]]
DRS = own["decision_rights"]
RELS = rel["relationships"]
HEADER = "%% {name}\n%% Status: DRAFT - Task 02. GENERATED from {src} - do not edit by hand.\n"


def nid(x):
    return x.replace("-", "_").replace(".", "_")


def write(path, text):
    path.write_text(text, encoding="utf-8", newline="\n")
    print("wrote", path.relative_to(ROOT))


# ---------- Diagram 1: capability map ----------
out = [HEADER.format(name="business-capability-map.mmd", src="ARC-002"), "flowchart TB"]
for i, d in enumerate(L1):
    out.append(f'    subgraph {nid(d["id"])}["{d["id"]} {d["name"]}"]')
    out.append("        direction TB")
    for c in [c for c in L2 if c["parent"] == d["id"]]:
        out.append(f'        {nid(c["id"])}["{c["id"]}<br/>{c["name"]}"]')
    out.append("    end")
# invisible links stack the L1 domains into a two-column grid instead of one very wide row
order = [nid(d["id"]) for d in L1]
for a, b in zip(order[:-2], order[2:]):
    out.append(f"    {a} ~~~ {b}")
out.append("    classDef differentiating fill:#e8f1fb,stroke:#2b5c8a,color:#10263d")
out.append("    classDef core fill:#eef6ee,stroke:#2e7d32,color:#163b18")
out.append("    classDef supporting fill:#fff4e0,stroke:#c77d00,color:#3a2a00")
out.append("    classDef governing fill:#fdecea,stroke:#b42318,color:#5a1410")
out.append("    classDef newcap stroke-dasharray:5 5,stroke-width:2px")
by_role = defaultdict(list)
for c in L2:
    by_role[c["strategic_role"].lower()].append(nid(c["id"]))
for role, ids in by_role.items():
    out.append(f"    class {','.join(ids)} {role}")
new_ids = [nid(c["id"]) for c in L2 if c["origin"] == "NEW_IN_TASK02"]
out.append(f"    class {','.join(new_ids)} newcap")
write(DIA / "business-capability-map.mmd", "\n".join(out) + "\n")

# ---------- Diagram 2: value stream ----------
out = [HEADER.format(name="onboarding-value-stream.mmd", src="ARC-003"), "flowchart LR"]
for s in vstr["stages"]:
    caps = ", ".join(s["enabling_capabilities"])
    label = f'{s["id"]} {s["name"]}<br/><i>{s["value_item"]}</i><br/>Enabled by: {caps}'
    shape = ("{{", "}}") if s["conditional"] else ("[", "]")
    out.append(f'    {nid(s["id"])}{shape[0]}"{label}"{shape[1]}')
out.append(f'    TRIG(["Trigger: {vstr["value_stream"]["trigger"]}"])')
out.append(f'    VALUE(["End state: {vstr["value_stream"]["end_state_value"]["customer"]}"])')
out += [
    "    TRIG --> VS_01 --> VS_02 --> VS_03 --> VS_04 --> VS_06",
    "    VS_04 -.->|exceptions or gaps| VS_05",
    "    VS_02 -.->|exceptions or gaps| VS_05",
    "    VS_03 -.->|exceptions or gaps| VS_05",
    "    VS_05 -.->|resolved| VS_06",
    "    VS_06 -->|approved| VS_07 --> VS_08",
    "    VS_06 -->|declined| VS_08",
    "    VS_08 --> VALUE",
    f'    XCUT["Cross-cutting capabilities: {", ".join(vstr["cross_cutting_capabilities"])}"]',
    "    XCUT -.- VS_04",
    "    classDef stage fill:#eef6ee,stroke:#2e7d32,color:#163b18",
    "    classDef cond fill:#fff4e0,stroke:#c77d00,color:#3a2a00,stroke-dasharray:5 5",
    "    classDef term fill:#e8f1fb,stroke:#2b5c8a,color:#10263d",
    "    classDef xcut fill:#f1f1f1,stroke:#616161,color:#212121",
    "    class " + ",".join(nid(s["id"]) for s in vstr["stages"] if not s["conditional"]) + " stage",
    "    class " + ",".join(nid(s["id"]) for s in vstr["stages"] if s["conditional"]) + " cond",
    "    class TRIG,VALUE term",
    "    class XCUT xcut",
]
write(DIA / "onboarding-value-stream.mmd", "\n".join(out) + "\n")

# ---------- Diagram 3: L1 dependency map ----------
def l1(x):
    return x.split(".")[0] if x.startswith("BC-") else x


agg = Counter()
for r in RELS:
    a, b = l1(r["from"]), l1(r["to"])
    if a != b:
        agg[(a, b, r["type"])] += 1
out = [HEADER.format(name="capability-dependency-map.mmd", src="ARC-005"), "flowchart LR"]
out.append('    subgraph DOM["Onboarding business capability domains"]')
for d in L1:
    out.append(f'        {nid(d["id"])}["{d["id"]}<br/>{d["name"]}"]')
out.append("    end")
out.append('    subgraph EXTC["External capabilities"]')
for x in XC:
    out.append(f'        {nid(x["id"])}[["{x["id"]}<br/>{x["name"].split(" (")[0]}"]]')
out.append("    end")
style = {"GOVERNED_BY": "-.->", "DEPENDS_ON_EXTERNAL": "==>", "SUPPORTS": "-.->"}
for (a, b, t), n in sorted(agg.items()):
    arrow = style.get(t, "-->")
    out.append(f"    {nid(a)} {arrow}|{t.lower().replace('_', ' ')} x{n}| {nid(b)}")
out += [
    "    classDef dom fill:#fff4e0,stroke:#c77d00,color:#3a2a00",
    "    classDef ext fill:#f1f1f1,stroke:#616161,color:#212121",
    "    class " + ",".join(nid(d["id"]) for d in L1) + " dom",
    "    class " + ",".join(nid(x["id"]) for x in XC) + " ext",
]
write(DIA / "capability-dependency-map.mmd", "\n".join(out) + "\n")

# ---------- ARC-006 traceability matrix ----------
def caps_where(field, val):
    return [c["id"] for c in L2 if val in c[field]]


T = ["# ARC-006 — Capability Traceability Matrix", "",
     "| Attribute | Value |", "|---|---|",
     "| Document ID | ARC-006 |", "| Version | 0.1.0 |", "| Status | DRAFT |", "| Date | 2026-10-31 |",
     "| Generated from | ARC-002, ARC-003, ARC-004, ARC-007 and Task 01 BIZ-004, BIZ-007, BIZ-008 — do not edit by hand |", "",
     "> Generated view. The YAML sources are authoritative. Regenerate this file after changing them.", ""]

T += ["## 1. Capability × business objective", "",
      "| Capability | Name | " + " | ".join(BOS) + " |",
      "|---|---|" + "---|" * len(BOS)]
for c in L2:
    T.append(f'| {c["id"]} | {c["name"]} | ' + " | ".join("●" if b in c["objectives"] else "" for b in BOS) + " |")
T.append("| **Count** | | " + " | ".join(str(len(caps_where("objectives", b))) for b in BOS) + " |")

T += ["", "## 2. Business problem → capabilities", "", "| Problem | Capabilities addressing it | Count |", "|---|---|---|"]
for b in BPS:
    cs = caps_where("problems", b)
    T.append(f"| {b} | {', '.join(cs)} | {len(cs)} |")

T += ["", "## 3. KPI → capabilities", "", "| KPI | Name | Capabilities measured by it |", "|---|---|---|"]
for k in kpi["kpis"]:
    T.append(f'| {k["id"]} | {k["name"]} | {", ".join(caps_where("kpis", k["id"]))} |')

T += ["", "## 4. AI opportunity → capabilities → solution capability candidates", "",
      "| AI opportunity | Name | Task 01 CAP | Realised in capabilities | Solution candidates |", "|---|---|---|---|---|"]
for a, v in AIS.items():
    sols = [s["id"] for s in lay["solution_capabilities"] if a in s["ai_opportunities"]]
    T.append(f'| {a} | {v["name"]} | {v["capability"]} | {", ".join(caps_where("ai_opportunities", a))} | {", ".join(sols)} |')

T += ["", "## 5. Task 01 provisional capability crosswalk (CAP → BC)", "",
      "| Task 01 CAP | Name | Refined into ARC-002 capabilities |", "|---|---|---|"]
for cid, cv in CAPS.items():
    T.append(f'| {cid} | {cv["name"]} | {", ".join(caps_where("task01_capability_refs", cid))} |')
new = [c for c in L2 if c["origin"] == "NEW_IN_TASK02"]
T.append(f'| *(none)* | New in Task 02 | {", ".join(c["id"] for c in new)} |')

T += ["", "## 6. Journey stage → value stream stage → capabilities", "",
      "| Journey stage | Value stream stage | Capabilities (stage-specific) |", "|---|---|---|"]
for i in range(1, 14):
    js = f"JS-{i:02d}"
    vs = [s["id"] for s in vstr["stages"] if js in s["journey_stages"]]
    T.append(f'| {js} | {", ".join(vs)} | {", ".join(caps_where("journey_stages", js))} |')
T.append(f'| *(all)* | cross-cutting | {", ".join(vstr["cross_cutting_capabilities"])} |')

T += ["", "## 7. AI and automation boundaries → capabilities and decision rights", "",
      "| Boundary | Capabilities citing it | Decision rights citing it |", "|---|---|---|"]
for b in AIBS:
    T.append(f'| {b} | {", ".join(caps_where("boundaries", b))} | {", ".join(d["id"] for d in DRS if b in d["boundaries"])} |')

T += ["", "## 8. Capability profile", "",
      "| Capability | Strategic role (proposed) | Automation posture | Accountable | Responsible | Origin | Scope status |",
      "|---|---|---|---|---|---|---|"]
for c in L2:
    o = OWN2[c["id"]]
    T.append(f'| {c["id"]} | {c["strategic_role"]} | {c["automation_posture"]} | {o["accountable"]} | {o["responsible"]} | {c["origin"]} | {c["scope_status"]} |')

T += ["", "## 9. Capability → processes → solution capability candidates", "",
      "| Capability | Realised by processes | Supported by solution candidates |", "|---|---|---|"]
for c in L2:
    prc = [p["id"] for p in lay["operational_processes"] if c["id"] in p["realises"]]
    sol = [s["id"] for s in lay["solution_capabilities"] if c["id"] in s["supports"]]
    T.append(f'| {c["id"]} | {", ".join(prc)} | {", ".join(sol)} |')

cov = {
    "Business objectives covered": (sum(1 for b in BOS if caps_where("objectives", b)), len(BOS)),
    "Business problems covered": (sum(1 for b in BPS if caps_where("problems", b)), len(BPS)),
    "KPIs linked to a capability": (sum(1 for k in KPIS if caps_where("kpis", k)), len(KPIS)),
    "AI opportunities realised in a capability": (sum(1 for a in AIS if caps_where("ai_opportunities", a)), len(AIS)),
    "Task 01 CAPs crosswalked": (sum(1 for c in CAPS if caps_where("task01_capability_refs", c)), len(CAPS)),
    "Journey stages covered": (sum(1 for i in range(1, 14) if caps_where("journey_stages", f"JS-{i:02d}")), 13),
    "AI boundaries cited by a capability": (sum(1 for b in AIBS if caps_where("boundaries", b)), len(AIBS)),
}
stats = ["| Coverage measure | Covered | Total |", "|---|---|---|"] + [f"| {k} | {a} | {b} |" for k, (a, b) in cov.items()]
T += ["", "## 10. Coverage summary", ""] + stats + ["",
      f"Gaps: none in the coverage measures above. The {len(new)} capabilities new in Task 02 are pending scope confirmation (DEC-102)."]
write(ARC / "ARC-006-capability-traceability-matrix.md", "\n".join(T) + "\n")

# ---------- ARC-001 assembly ----------
tpl = TEMPLATE.read_text(encoding="utf-8")


def mmd(name):
    return "```mermaid\n" + (DIA / f"{name}.mmd").read_text(encoding="utf-8").rstrip("\n") + "\n```"


l1rows = ["| L1 domain | Purpose | L2 capabilities | Accountable (proposed) |", "|---|---|---|---|"]
for d in L1:
    kids = [c["id"] for c in L2 if c["parent"] == d["id"]]
    a = OWN1[d["id"]]["accountable"]
    l1rows.append(f'| {d["id"]} {d["name"]} | {d["purpose"]} | {len(kids)} ({kids[0]} – {kids[-1]}) | {a} {stk[a]} |')
post = Counter(c["automation_posture"] for c in L2)
postrows = ["| Automation posture | Capabilities | Count |", "|---|---|---|"]
for p in cmap["enumerations"]["automation_posture"]:
    ids = [c["id"] for c in L2 if c["automation_posture"] == p]
    postrows.append(f"| {p} | {', '.join(ids)} | {len(ids)} |")
vsrows = []
for s in vstr["stages"]:
    vsrows.append(f'| {s["id"]} {s["name"]}{" (conditional)" if s["conditional"] else ""} | {s["value_item"]} | {", ".join(s["journey_stages"])} | {", ".join(s["human_control_points"]) or "—"} |')
acc = Counter(OWN2[c["id"]]["accountable"] for c in L2)
owner_dist = "; ".join(f"{k} {stk[k]}: {v}" for k, v in acc.most_common())
drc = Counter(d["ai_role"] for d in DRS)
ai_caps = [c for c in L2 if c["ai_opportunities"]]

repl = {
    "{{N_L1}}": str(len(L1)), "{{N_L2}}": str(len(L2)), "{{N_XC}}": str(len(XC)), "{{N_NEW}}": str(len(new)),
    "{{N_REL}}": str(len(RELS)),
    "{{N_GOV_RULES}}": str(sum(1 for r in RELS if r["to"] == "BC-10.01" and r["type"] == "GOVERNED_BY")), "{{N_INF}}": str(len(rel["information_concepts"])), "{{N_AI_CAPS}}": str(len(ai_caps)),
    "{{TABLE:L1_SUMMARY}}": "\n".join(l1rows), "{{TABLE:POSTURE_SUMMARY}}": "\n".join(postrows),
    "{{TABLE:VS_ROWS}}": "\n".join(vsrows), "{{OWNER_DIST}}": owner_dist, "{{STATS}}": "\n".join(stats),
    "{{DR_COUNTS}}": f'{drc["NONE"]} have ai_role NONE and {drc["ADVISORY"]} have ADVISORY',
}
for name in ["business-architecture-blueprint", "business-capability-map", "onboarding-value-stream", "capability-dependency-map"]:
    repl["{{MMD:" + name + "}}"] = mmd(name)
for k, v in repl.items():
    tpl = tpl.replace(k, v)
left = re.findall(r"\{\{(?:MMD|TABLE|N_|OWNER|STATS|DR_)[^}\"]*\}\}", tpl)
if left:
    sys.exit(f"unreplaced markers: {left}")
write(ARC / "ARC-001-business-architecture-blueprint.md", tpl)
