import os, json, requests
TH = "https://graph.threads.net/v1.0"
t = os.environ["THREADS_TOKEN"]
st = json.load(open("state.json", encoding="utf-8"))
ids = [x.strip() for x in os.environ.get("IDS", "").split(",") if x.strip()]
def g(path, **p):
    p["access_token"] = t
    r = requests.get(f"{TH}/{path}", params=p, timeout=30)
    try: return r.json()
    except Exception: return {"status": r.status_code, "text": r.text[:300]}
for q in ids:
    i = (st.get(q) or {}).get("ids", [q])[0]
    print(f"== {q} {i}")
    print(json.dumps(g(i, fields="id,permalink,timestamp,hide_status,is_reply,replied_to,media_type,is_quote_post,text,children{id,media_type}"), ensure_ascii=False))
    ins = g(f"{i}/insights", metric="views,likes,replies,reposts,quotes,shares")
    print("INS", q, {d["name"]: (d.get("values") or [{}])[0].get("value", d.get("total_value", {}).get("value")) for d in ins.get("data", [])} if "data" in ins else ins)
root = os.environ.get("ROOT")
if root:
    i = (st.get(root) or {}).get("ids", [root])[0]
    for e in ("replies", "conversation"):
        print(f"== {root} /{e}")
        print(json.dumps(g(f"{i}/{e}", fields="id,text,permalink,hide_status,is_reply,replied_to,username,timestamp"), ensure_ascii=False))
