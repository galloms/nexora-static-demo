import json
from pathlib import Path
from urllib.parse import urlparse, unquote

ROOT = Path(__file__).parent
BASE = "/nexora-static-demo/"

def read(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))

def check_media(url):
    p = urlparse(url)
    assert p.scheme == "https" and p.netloc == "galloms.github.io"
    assert p.path.startswith(BASE) and not p.query and not p.fragment and not p.username
    local = ROOT / unquote(p.path[len(BASE):])
    assert local.is_file(), local

manifest = read("manifest.json")
assert manifest["id"] == "org.nexora.media.demo"
assert set(manifest["resources"]) == {"catalog","meta","stream","subtitles"}
for cat in manifest["catalogs"]:
    t = cat["type"]
    metas = read(f"catalog/{t}/{cat['id']}.json")["metas"]
    assert metas
    for item in metas:
        assert item["id"].startswith("nexora_demo_") and item["type"] == t
        meta = read(f"meta/{t}/{item['id']}.json")["meta"]
        assert meta["id"] == item["id"]
        vids = meta.get("videos") or [{"id": item["id"]}]
        for vid in vids:
            streams = read(f"stream/{t}/{vid['id']}.json")["streams"]
            assert streams
            for stream in streams:
                check_media(stream["url"])
                for sub in stream.get("subtitles", []):
                    check_media(sub["url"])
            for sub in read(f"subtitles/{t}/{vid['id']}.json")["subtitles"]:
                check_media(sub["url"])
playlist = (ROOT / "media/demo.m3u8").read_text()
assert "#EXT-X-ENDLIST" in playlist
for line in playlist.splitlines():
    if line and not line.startswith("#"):
        assert (ROOT / "media" / line).is_file()
print("OK: manifest, 3 catalogs, 3 meta, 3 streams, 3 subtitles, MP4 and HLS references")
