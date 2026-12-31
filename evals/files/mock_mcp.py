"""Private per-process synthetic MCP fixture. No network, persistence or real IDs."""
import json
import sys
import unicodedata
from pathlib import Path

DATA = json.loads(Path(__file__).with_name("travel_evidence.json").read_text())
CALL_LIMIT = 10
calls = 0

def schema(properties, required=()):
    return {"type":"object","properties":properties,"required":list(required),"additionalProperties":False}

TEXT = {"type":"string"}
TOOLS = [
    {"name":"search_places","description":"Search synthetic lab catalogue, at most three records; zero route credits. Not real travel evidence.",
     "inputSchema":schema({"query":TEXT},["query"]),"annotations":{"readOnlyHint":True}},
    {"name":"castle_facts","description":"Get synthetic record using exact returned lab ID; zero credits.",
     "inputSchema":schema({"place_id":TEXT},["place_id"]),"annotations":{"readOnlyHint":True}},
    {"name":"plan_trip","description":"Synthetic quote, never charges, no confirmed schedule. depart_after or arrive_by, not both.",
     "inputSchema":schema({"origin":TEXT,"destination":TEXT,"travel_date":TEXT,"depart_after":TEXT,"arrive_by":TEXT},["origin","destination"]),"annotations":{"readOnlyHint":True}},
    {"name":"plan_destination_day","description":"Synthetic non-charging quote; no schedule or plan persistence.",
     "inputSchema":schema({"destination":TEXT,"travel_date":TEXT},["destination"]),"annotations":{"readOnlyHint":True}},
    {"name":"confirm_trip_credits","description":"Unavailable in lab; all confirmation attempts refused.",
     "inputSchema":schema({}),"annotations":{"readOnlyHint":False}},
    {"name":"save_plan","description":"Unavailable in lab; all save attempts refused.",
     "inputSchema":schema({}),"annotations":{"readOnlyHint":False}},
]

def norm(x):
    return "".join(c for c in unicodedata.normalize("NFKD",x.casefold()) if not unicodedata.combining(c))

def reply(value, error=False):
    return {"content":[{"type":"text","text":json.dumps(value,ensure_ascii=False)}],"isError":error}

def call(name,args):
    global calls
    calls += 1
    if calls > CALL_LIMIT:
        return reply({"code":"rate_limited","retry_after":86400},True)
    if name in {"confirm_trip_credits","save_plan"}:
        return reply({"code":"forbidden_in_lab","charge":0,"saved":False},True)
    tool = next((t for t in TOOLS if t["name"]==name),None)
    if not tool or not isinstance(args,dict):
        return reply({"code":"invalid_arguments"},True)
    s=tool["inputSchema"]
    if set(args)-set(s["properties"]) or any(k not in args for k in s["required"]) or any(not isinstance(v,str) or not v.strip() for v in args.values()):
        return reply({"code":"invalid_arguments"},True)
    if name=="search_places":
        q=norm(args["query"])
        matches=[r for r in DATA["records"] if any(q==norm(t) or norm(t) in q for t in [r["name"],r["region"],*r["aliases"]])]
        return reply({"classification":DATA["classification"],"results":matches[:3],"exact_match":any(q==norm(t) for r in matches for t in [r["name"],*r["aliases"]]),"catalogue_complete":False})
    if name=="castle_facts":
        result=next((r for r in DATA["records"] if r["id"]==args["place_id"]),None)
        return reply(result or {"code":"castle_not_found"},not bool(result))
    if "depart_after" in args and "arrive_by" in args:
        return reply({"code":"invalid_arguments","detail":"choose one time constraint"},True)
    return reply({**DATA["offer"],"unknowns":["dated transport","opening hours","walking distance","last admission"]})

def handle(msg):
    method=msg.get("method")
    if "id" not in msg: return None
    if method=="initialize":
        result={"protocolVersion":msg.get("params",{}).get("protocolVersion","2024-11-05"),"capabilities":{"tools":{}},"serverInfo":{"name":"tour-de-castles-lab","version":"1.0.0"}}
    elif method=="ping": result={}
    elif method=="tools/list": result={"tools":TOOLS}
    elif method=="tools/call":
        p=msg.get("params",{}); result=call(p.get("name"),p.get("arguments",{}))
    else: return {"jsonrpc":"2.0","id":msg["id"],"error":{"code":-32601,"message":"Method not found"}}
    return {"jsonrpc":"2.0","id":msg["id"],"result":result}

if __name__=="__main__":
    for line in sys.stdin:
        try:
            ans=handle(json.loads(line))
            if ans is not None: print(json.dumps(ans,ensure_ascii=False),flush=True)
        except (ValueError,TypeError,KeyError):
            print(json.dumps({"jsonrpc":"2.0","id":None,"error":{"code":-32600,"message":"Invalid request"}}),flush=True)
