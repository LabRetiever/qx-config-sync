"""Inject personal subscription + MITM cert from secrets into the built config,
then push the result to a secret Gist. Skips gracefully if secrets are absent.
Never prints secret values."""
import json, os, re, sys, urllib.request, urllib.error

CONF = "MyQuantumultX_Local.conf"
OUT = "MyQuantumultX_Personal.conf"

sub = os.environ.get("QX_SUBSCRIPTION_URL", "").strip()
passphrase = os.environ.get("QX_MITM_PASSPHRASE", "").strip()
p12 = os.environ.get("QX_MITM_P12", "").strip()
gist_id = os.environ.get("QX_GIST_ID", "").strip()
gist_token = os.environ.get("QX_GIST_TOKEN", "").strip()

if not (sub or passphrase or p12):
    print("No personal secrets set; skipping personal config injection.")
    sys.exit(0)

text = open(CONF, encoding="utf-8").read()

if sub and sub not in text:
    line = f"{sub}, tag=我的订阅, update-interval=86400, opt-parser=true, enabled=true\n"
    text = re.sub(r"(\[server_remote\]\n)", r"\1" + line, text, count=1)
    print("Subscription injected into [server_remote].")

if passphrase or p12:
    # remove existing passphrase/p12 lines if any
    text = re.sub(r"(?m)^passphrase\s*=.*\n", "", text)
    text = re.sub(r"(?m)^p12\s*=.*\n", "", text)
    block = ""
    if passphrase:
        block += f"passphrase = {passphrase}\n"
    if p12:
        block += f"p12 = {p12}\n"
    text = re.sub(r"(\[mitm\]\n)", r"\1" + block, text, count=1)
    print("MITM passphrase/p12 injected into [mitm].")

open(OUT, "w", encoding="utf-8").write(text)

if gist_id and gist_token:
    payload = json.dumps({"files": {OUT: {"content": text}}}).encode()
    req = urllib.request.Request(
        f"https://api.github.com/gists/{gist_id}",
        data=payload, method="PATCH",
        headers={"Authorization": f"Bearer {gist_token}",
                 "Accept": "application/vnd.github+json",
                 "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            print(f"Gist updated: HTTP {resp.status}")
    except urllib.error.HTTPError as e:
        print(f"WARNING: Gist update failed: HTTP {e.code} {e.reason}. "
              "Check QX_GIST_TOKEN (expired/revoked?) and QX_GIST_ID secrets. "
              "Public config build is unaffected.")
    except Exception as e:
        print(f"WARNING: Gist update failed: {type(e).__name__}: {e}. "
              "Public config build is unaffected.")
else:
    print("QX_GIST_ID / QX_GIST_TOKEN not set; personal config built locally only (not committed).")
