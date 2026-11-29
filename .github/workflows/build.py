import re, pathlib, urllib.request

EMBEDS = {"nsfs-530": "v8rtjltvkzy3"}
UA = "Mozilla/5.0"

def tb(n, b):
    d = "0123456789abcdefghijklmnopqrstuvwxyz"; o = ""
    while n: o = d[n % b] + o; n //= b
    return o or "0"

def up(h):
    m = re.search(r"}\('(.*?)',(\d+),(\d+),'(.*?)'\.split\('\|'\)\)\)", h, re.S)
    if not m: return h
    p, b, n, k = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4).split("|")
    for i in range(n - 1, -1, -1):
        if i < len(k) and k[i]:
            p = re.sub(r"\b" + tb(i, b) + r"\b", lambda x, i=i: k[i], p)
    return p

def res(e):
    q = urllib.request.Request("https://kamehaus.net/e/" + e,
        headers={"User-Agent": UA, "Referer": "https://roshy.tv/"})
    j = up(urllib.request.urlopen(q, timeout=25).read().decode("utf-8", "ignore"))
    u = re.findall(r"https?://[^\"'\s]+\.m3u8[^\"'\s]*", j) or \
        ["https://kamehaus.net" + x for x in re.findall(r"/[^\"'\s]+\.m3u8[^\"'\s]*", j)]
    if not u: raise Exception("no stream")
    return u[0]

o = pathlib.Path("out"); o.mkdir(exist_ok=True)
lines = ["#EXTM3U"]
for s, e in EMBEDS.items():
    try:
        lines += ['#EXTINF:-1 group-title="JAV",' + s, res(e)]
    except Exception as x:
        print(s, x)
(o / "list.m3u").write_text("\n".join(lines) + "\n", encoding="utf-8")
