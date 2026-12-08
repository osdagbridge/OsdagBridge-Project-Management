"""Create the epics in epics.md as GitHub issues and put them on the board.

    python3 import_epics.py            # dry run: print what would be created
    python3 import_epics.py --apply    # create them (needs the Epic issue type)

Safe to run twice: each epic carries a hidden `<!-- planning-id: EP-xx -->` marker,
and epics whose marker is already in the repo are skipped.
"""
import json, re, subprocess, sys
from pathlib import Path

REPO = "osdagbridge/OsdagBridge-Project-Management"
ORG, PROJECT = "osdagbridge", 3


def parse(text):
    epics = []
    for block in re.split(r"^## (?=EP-\d+)", text, flags=re.M)[1:]:
        head, rest = block.split("\n", 1)
        pid, title = [s.strip() for s in head.split("·", 1)]
        fields_line, body = rest.split("\n", 1)
        assert fields_line.startswith("Fields:"), pid
        fields = dict(kv.strip().split("=", 1) for kv in fields_line[7:].split("|"))
        body = body.strip().removesuffix("---").strip()
        epics.append({"id": pid, "title": title, "fields": fields,
                      "body": f"{body}\n\n<!-- planning-id: {pid} -->"})
    return epics


def gh(*args, input=None):
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True, input=input).stdout


def gql(query, **vars):
    args = ["api", "graphql", "-f", f"query={query}"]
    for k, v in vars.items():
        args += ["-f", f"{k}={v}"]
    return json.loads(gh(*args))["data"]


def existing_ids():
    out = gh("issue", "list", "-R", REPO, "--state", "all", "--limit", "500", "--json", "body")
    return set(re.findall(r"planning-id: (EP-\d+)", out))


def apply(epics):
    types = {t["name"]: t["id"] for t in json.loads(gh("api", f"orgs/{ORG}/issue-types"))}
    if "Epic" not in types:
        sys.exit("The Epic issue type doesn't exist yet. Ask an org owner to add it.")
    proj = gql("query($o:String!){organization(login:$o){projectV2(number:%d){id fields(first:50){nodes{"
               "... on ProjectV2SingleSelectField{id name options{id name}}}}}}}" % PROJECT, o=ORG)
    proj = proj["organization"]["projectV2"]
    fields = {f["name"]: f for f in proj["fields"]["nodes"] if f}
    done = existing_ids()
    for e in epics:
        if e["id"] in done:
            print(f"skip   {e['id']} (already exists)")
            continue
        url = gh("issue", "create", "-R", REPO, "--title", e["title"], "--body-file", "-", input=e["body"]).strip()
        node = json.loads(gh("api", f"repos/{REPO}/issues/{url.rsplit('/', 1)[1]}"))["node_id"]
        gql("mutation($i:ID!,$t:ID!){updateIssue(input:{id:$i,issueTypeId:$t}){issue{id}}}", i=node, t=types["Epic"])
        item = gql("mutation($p:ID!,$c:ID!){addProjectV2ItemById(input:{projectId:$p,contentId:$c}){item{id}}}",
                   p=proj["id"], c=node)["addProjectV2ItemById"]["item"]["id"]
        for name, value in e["fields"].items():
            f = fields[name.capitalize()]
            opt = next(o["id"] for o in f["options"] if o["name"] == value)
            gql("mutation($p:ID!,$i:ID!,$f:ID!,$o:String!){updateProjectV2ItemFieldValue(input:{projectId:$p,"
                "itemId:$i,fieldId:$f,value:{singleSelectOptionId:$o}}){projectV2Item{id}}}",
                p=proj["id"], i=item, f=f["id"], o=opt)
        print(f"create {e['id']} {url}")


def selfcheck():
    sample = "## EP-99 · A test epic\nFields: team=Web Development | priority=High\n\nBody text.\n\n---\n"
    [e] = parse(sample)
    assert e["id"] == "EP-99" and e["title"] == "A test epic"
    assert e["fields"] == {"team": "Web Development", "priority": "High"}
    assert e["body"].startswith("Body text.") and "planning-id: EP-99" in e["body"]


if __name__ == "__main__":
    selfcheck()
    epics = parse((Path(__file__).parent / "epics.md").read_text())
    if "--apply" in sys.argv:
        apply(epics)
    else:
        for e in epics:
            f = e["fields"]
            print(f"{e['id']}  {e['title']}\n       team={f['team']} | workstream={f['workstream']} | priority={f['priority']}")
        print(f"\n{len(epics)} epics. Dry run only; nothing was created. Use --apply to create them.")
