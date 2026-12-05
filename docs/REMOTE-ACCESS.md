# Remote access: what the phone is allowed to do

The question this answers: *"what is the safest way to operate this machine from an Android phone, off my own network?"*
The answer is a capability, not an app, and the capability is deliberately five verbs wide.

## The surface

`tools/manager.py` (selftest: `python tools/manager.py --selftest`) exposes exactly:

| verb | method | effect |
|---|---|---|
`/repos` | GET | per-repository row counts and the last round line |
`/rows/<repo>?status=` | GET | rows, optionally filtered |
`/last/<repo>` | GET | the last round's summary line |
`/report` | GET | the same, across repositories, for the 07:05 check |
`/repos/<repo>/unblock` | POST | the **only write**: one row's status back to `pending`, idempotent, audited |

There is no verb that runs a command, reads a file by path, or touches a browser profile. The selftest asserts that
`/exec` is a 404 **with** a valid token, because a boundary that only stops strangers is not a boundary.

Refusals built in: no `MANAGER_TOKEN` means it will not start; a non-loopback host needs `MANAGER_ALLOW_NONLOOPBACK=1`
on purpose.

## The transport

**Tailscale on both ends** is the recommendation: zero inbound ports, device identity and ACLs, and a real HTTPS
certificate for `<host>.<tailnet>.ts.net`, so an APK needs no self-signed pinning.

| option | verdict |
|---|---|
Tailscale (+ the five verbs) | **safest**: a stolen phone can queue a row, not run a command |
Cloudflare Tunnel + Access | safe; traffic crosses a third party, and the APK must carry an Access token |
Telegram/Matrix bot adapter | safest *interface*: no APK at all, same five verbs behind a chat |
RDP over the tailnet | for a rare eyeball at a GUI; no third-party screen agent, no forwarded 3389 |
RustDesk | last resort, self-hosted relay, 2FA + permanent password deliberate; it hands over the whole desktop |
port-forwarded SSH/RDP, ngrok without auth | never |

## Rules for a custom APK

1. **No long-lived secrets in the APK.** No DeepSeek key, no YouTube profile, no Google cookies - those stay on the box.
2. The APK holds a **per-device token** (submit/read), revocable, expiring, kept in Android Keystore.
3. Talk only to the manager over TLS; the tailnet supplies the certificate.
4. Rotation is a two-step: delete the token row, remove the device from the tailnet.

## Why not just "expose the harness"

Because the whole week's evidence says a login screen is not a boundary. The manager's five verbs are a boundary: the
worst a compromised phone reaches is the same row a person would unblock at 3 am - and that action is written to
`manager_audit` with a timestamp.

## Running it as a service (measured 2026-12-05)

```powershell
powershell -NoProfile -File tools/manager-start.ps1                       # 127.0.0.1:8765
powershell -NoProfile -File tools/manager-start.ps1 -TailnetAddress 100.x.y.z
powershell -NoProfile -File tools/manager-stop.ps1
```

The token is created once in `%LOCALAPPDATA%\omp\manager-token`, ACL-restricted to the account (`icacls` shows the one
`kevin:(R)` entry), printed once on creation and never logged. Smoke against the live process:

| request | result |
|---|---|
`GET /repos` with no token | **401** |
`GET /repos` with the token | **200** |
`GET /exec` with the token | **404** |
`GET /report` | the per-repo last round, including a zero round's reason: `nothing runnable (blocked=1, done=10)` |

That last line is the point of the whole exercise: the phone sees the same sentence the log carries, and the sentence
says *why*, because a zero with no reason is how an hour of idling went unnoticed.
