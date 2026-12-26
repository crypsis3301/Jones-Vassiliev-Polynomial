"""Offline report with expandable derivations. Treat all passage text as data."""
from html import escape


def render(r):
    def e(text):
        return escape(str(text))

    def atom(name):
        return "<code>" + e(name) + "</code>"

    def rule(k):
        item = r["edges"][k]
        tail = " ∧ ".join(atom(p) for p in item["if"])
        text = (tail + " &rarr; " if tail else "") + atom(item["then"])
        return (f'<li><small class="{item["status"]}">{e(item["status"])}</small> {text}'
                f'<p>{e(item["reason"])}</p><aside>{e(item.get("source", k))}</aside></li>')

    def block(title, content, expand=False):
        return f'<details{" open" if expand else ""}><summary>{title}</summary>{content}</details>'

    target = r["claims"][r["goal"]]
    groups = iter(r["groups"])
    route_html = ""
    for i, plan in enumerate(target["plans"], 1):
        group = {} if plan["conflicts"] else next(groups)
        name = " + ".join(plan["missing"]) or "No open premise"
        label = "Inconsistent" if not group else f'Class {group["class"]}'
        if group.get("single_equivalent"):
            label += " · equivalent premise"
        heading = f'<b>{i:02d}</b> {e(name)} <span>{e(label)}</span>'
        inner = '<ol>' + ''.join(rule(k) for k in plan["steps"]) + '</ol>'
        if plan["conflicts"]:
            inner += '<p>Conflicts with ' + e(", ".join(plan["conflicts"])) + '</p>'
        route_html += block(heading, inner, i == 1)
    if not route_html:
        route_html = '<p>No recorded derivation reaches the target.</p>'
    tasks = ""
    for task in r["tasks"]:
        rows = "".join(f'<li><aside>{e(hit["path"])} · L{hit["line"]} · hop {hit["depth"]}</aside>'
                       f'<p>{e(hit["snippet"])}</p></li>' for hit in task["retrieved"])
        tasks += block(e(task["id"]), f'<p>{e(task["meaning"])}</p><p>{e(task["issue"])}</p>'
                       f'<p><strong>Test</strong> &nbsp;{e(task["test"])}</p>'
                       f'<p><strong>Search</strong> &nbsp;{e(task["query"])}</p><ul>{rows}</ul>')
    checks = ""
    for a in r["ablation"]:
        checks += block(e(", ".join(a["remove"])), '<p>Derived statements lost &nbsp; ' +
                        e(", ".join(a["lost"]) or "None") + "</p><p>Plans lost &nbsp; " +
                        e(" / ".join(" + ".join(p) or "unconditional proof" for p in a["routes_removed"]) or "None") +
                        "</p><p>Result &nbsp; " + e(a["state"]) + "</p>")
    evidence = ""
    for name, obj in r["claims"].items():
        if name == r["goal"]:
            continue
        inner = ''.join('<ol>' + ''.join(rule(k) for k in plan['steps']) + '</ol>'
                        for plan in obj["plans"] if not plan["conflicts"])
        evidence += block(e(name) + f' <span>{e(obj["state"])}</span>', inner or '<p>No viable derivation.</p>')
    rejected = "".join(rule(k) for k, item in r["edges"].items() if item["status"] == "refuted")
    stats = [(len(r["groups"]), "viable plans"), (len({g["class"] for g in r["groups"]}), "classes without the goal"),
             (len(r["tasks"]), "open tasks"), (len(r["established"]), "inputs and consequences")]
    header = ''.join(f'<div><strong>{n}</strong><br>{title}</div>' for n,title in stats)
    return """<!doctype html><html lang=en><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1">
<title>Mathematical exploration</title><style>
*{box-sizing:border-box}body{margin:0;background:#f7f6f1;color:#172e32;font:16px/1.5 system-ui,sans-serif}
main,header{width:min(94%,960px);margin:auto;padding:26px 10px}
nav{background:#123437;color:white}h1,h2{font:normal clamp(29px,4vw,44px)/1.15 Georgia,serif;letter-spacing:-.02em;margin:18px 0}
h2{font-size:28px;margin-top:34px}header p{color:#d2e5df}aside,code,small,.id{font:13px/1.5 ui-monospace,monospace;overflow-wrap:anywhere}
.id{text-transform:uppercase;letter-spacing:.12em;color:#b5dfce}section{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:26px}
section div{border-top:1px solid #689290;padding-top:9px;font-size:13px;color:#d9eee7}section strong{color:#fff;font:30px Georgia,serif}
details{background:#fff;margin-bottom:8px;border:1px solid #d6dfda;border-radius:6px;padding:0 18px;overflow-wrap:anywhere}summary{cursor:pointer;padding:15px 0;font-weight:600}
summary b{color:#397a6e;font:14px monospace;margin:0 12px 0 4px}span{float:right;font-size:13px;font-weight:500;color:#85540a}
small{padding:3px 7px;background:#dbece4;color:#144438;border-radius:5px}small.open,small.candidate{background:#ffe9bc;color:#6d4300}
small.refuted{background:#ffe0dc;color:#943d31}ol,ul{padding-left:23px}li{padding:10px 0;border-top:1px solid #e1e8e5}li p{margin:8px 0}
aside{color:#536b70}code{font-size:14px}a{color:#165c56;margin-right:16px;display:inline-block}
@media(max-width:620px){section{grid-template-columns:1fr 1fr}span{float:none;display:block}}
</style><nav><header>""" + f"""
<div class=id>Mathematical exploration &nbsp; / &nbsp; {e(r['state'])}</div>
<h1>{e(r['title'])}</h1><p>{e(r['scope'])}</p><section>{header}</section></header></nav>
<main><a href="#plans">Derivations</a><a href="#tasks">Assignments</a><a href="#checks">Ablations</a><a href="#results">Evidence</a>
<h2 id=plans>Derivations</h2>
<p>Open a plan to inspect the proof steps in order. Two plans share a class when the recorded implications interderive their premises without first concluding the goal. An equivalent premise alone would settle the goal in either direction.</p>
{route_html}
<h2 id=tasks>Research assignments</h2><p>Quoted passages are unverified search leads. Each task names a way to test its weakest step.</p>{tasks}
<h2 id=checks>Remove one input or rule</h2><p>Each run starts from the original library. A result can survive removal through another proof.</p>{checks}
<h2 id=results>Other questions</h2>{evidence}<h2>Rejected claims</h2><ul>{rejected}</ul>
<aside>Library {e(r["library_id"])}<br>Derivations are relative to supplied mathematical inputs. The replay checks inference structure only.</aside>
</main></html>"""
