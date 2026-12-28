"""Read-only release audit and download counts for the published Huiying version."""
import json
import shutil
import subprocess
from urllib.error import HTTPError
from pathlib import Path
from urllib.request import urlopen

root = Path(__file__).resolve().parent
manifest = json.loads((root / "release.json").read_text(encoding="utf8"))
tag = "huiying-windows-v" + manifest["version"]
repo = "ufolong-bot/software-releases"
endpoint = f"repos/{repo}/releases/tags/{tag}"
try:
    with urlopen(f"https://api.github.com/{endpoint}", timeout=25) as response:
        release = json.load(response)
except HTTPError as error:
    gh = shutil.which("gh")
    if error.code not in (403, 429) or not gh:
        raise
    release = json.loads(subprocess.check_output(
        [gh, "api", "--hostname", "github.com", endpoint], timeout=30
    ))
if release["draft"] or release["prerelease"] or release["tag_name"] != tag:
    raise SystemExit("Unexpected release status")
assets = {a["name"]: a for a in release["assets"]}
with urlopen("https://software.piano.com.cn/huiying/download.html", timeout=25) as response:
    page = response.read().decode("utf8")
expected = {v["name"]: v for v in manifest["assets"].values()}
if set(assets) != set(expected) | {"SHA256SUMS.txt"}:
    raise SystemExit("Check missing or unexpected release files")
for name, asset in assets.items():
    if asset["state"] != "uploaded" or asset["browser_download_url"] not in page:
        raise SystemExit(f"Check download link for {name}")
    if name in expected:
        item = expected[name]
        if asset["size"] != item["bytes"] or asset["digest"] != "sha256:" + item["sha256"]:
            raise SystemExit(f"Size or SHA-256 mismatch for {name}")
    print(f"{name}  {asset['download_count']} downloads")
print(tag, "OK")
