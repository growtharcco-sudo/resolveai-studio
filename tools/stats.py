"""Read-only: public numbers of every posted Reel (views, likes, comments, average watch time). Posts nothing."""
import os, sys, json, glob, requests
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "poster"))
import instagram, youtube
R = {os.path.basename(os.path.dirname(f)): json.load(open(f)) for f in sorted(glob.glob("posted/*/result.json"))}
yt = {}
try:
    ids = [r["yt_video_id"] for r in R.values() if r.get("yt_video_id")]
    c = youtube._client()
    for i in range(0, len(ids), 50):
        for v in c.videos().list(part="statistics", id=",".join(ids[i:i + 50])).execute()["items"]: yt[v["id"]] = v["statistics"]
except Exception as e: print("YouTube stats failed:", str(e)[:160])
tok = instagram._env("IG_TOKEN"); base = instagram._base(tok); uid = instagram._env("IG_USER_ID")
r = requests.get(f"{base}/{uid}", params={"fields": "followers_count,media_count", "access_token": tok}, timeout=30).json()
print("IG followers", r.get("followers_count"), "posts", r.get("media_count"))
for k, v in R.items():
    s = yt.get(v.get("yt_video_id"), {}); ig = {}
    if v.get("ig_media_id"):
        for ms in ("views,reach,saved,shares,ig_reels_avg_watch_time", "views,reach,saved,shares", "reach"):
            q = requests.get(f"{base}/{v['ig_media_id']}/insights", params={"metric": ms, "access_token": tok}, timeout=30)
            if q.ok: ig = {m["name"]: m["values"][0]["value"] for m in q.json()["data"]}; break
        else:
            ig = {"err": q.json().get("error", {}).get("message", "")[:60]}
            q = requests.get(f"{base}/{v['ig_media_id']}", params={"fields": "like_count,comments_count", "access_token": tok}, timeout=30)
            if q.ok: ig.update({a: b for a, b in q.json().items() if a != "id"})
    print(k, "| YT", s.get("viewCount"), "l", s.get("likeCount"), "| IG", " ".join(f"{a}={b}" for a, b in ig.items()))
