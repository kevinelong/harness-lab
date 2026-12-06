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
Telegram/Matrix bot adapter | safest *interface*: no APK, same five verbs behind a chat - but it needs a bridge process holding a bot token **and** the manager token, so it is two secrets and code that does not exist yet, not a zero-secret first step |
RDP over the tailnet | for a rare eyeball at a GUI; no third-party screen agent, no forwarded 3389 |
RustDesk | last resort, self-hosted relay, 2FA + permanent password deliberate; it hands over the whole desktop |
port-forwarded SSH/RDP, ngrok without auth | never |

## Rules for a custom APK

1. **No long-lived secrets in the APK.** No DeepSeek key, no YouTube profile, no Google cookies - those stay on the box.
2. The APK holds a **per-device token** (submit/read), revocable, expiring, kept in Android Keystore.
3. Talk only to the manager over TLS; the tailnet supplies the certificate.
4. **Revocation is per device, and it takes effect on the next request** (measured 2026-12-06). Tokens live in a
   registry at `%LOCALAPPDATA%\omp\manager-tokens.json` - a hash per device, a created date, an optional expiry and a
   revocation stamp - and the service re-reads it when its mtime moves:

   ```
   python tools\manager.py --issue phone --label "S23" --days 365   # prints the value once, stores its SHA-256
   python tools\manager.py --list                                   # who exists, and whether each is live
   python tools\manager.py --revoke phone                           # that device's next request is a 401
   ```

   The registry holds no plaintext token, so a copy of it grants nothing. The five verbs are unchanged; only the
   caller's identity is. Before this, `MANAGER_TOKEN` was read once at `--serve`, so revoking one phone meant
   restarting the service for every device - the reason this exists. The legacy single token is still honoured **only
   when no registry exists**, and `manager-start.ps1` stops minting it the moment one does.

## Why not just "expose the harness"

Because the whole week's evidence says a login screen is not a boundary. The manager's five verbs are a boundary: the
worst a compromised phone reaches is the same row a person would unblock at 3 am - and that action is written to
`manager_audit` with a timestamp.

## Running it as a service (measured 2026-12-05)

```powershell
powershell -NoProfile -File tools/manager-start.ps1                       # 127.0.0.1:8765
powershell -NoProfile -File tools/manager-start.ps1 -Address 100.x.y.z    # the tailnet interface
powershell -NoProfile -File tools/manager-stop.ps1
```

The parameter is `-Address`. There is no `-TailnetAddress`; passing it is a binder error, so a note that says
`-TailnetAddress 100.x.y.z` is a note that has never been run. The script sets `MANAGER_ALLOW_NONLOOPBACK=1` itself for
any host other than loopback, which is the flag `manager.py` refuses to start without.

**Do not bind a logon task to `100.x` without a delay.** At logon the Tailscale interface may not be up yet, the bind
fails, and `manager-start.ps1` exits 1 - the surface is then down exactly when the phone expects it. A 30 s trigger
delay (or a retry loop) is the difference between a service and a race.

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

## There is no client for this surface today (measured 2026-12-05)

`_auth` accepts exactly one shape: an `Authorization: Bearer <token>` header, compared with `hmac.compare_digest`.
Everything a stock phone app can send instead was probed against the live process and refused:

| client-shaped request | result |
|---|---|
`GET /repos?token=<token>` | **401** |
`GET /repos` with HTTP Basic `-u x:<token>` | **401** |
`GET /repos` with `Authorization: Bearer nope` | **401** |

No phone browser can set a request header by navigating, so **there is no browser path**; Element and Telegram speak
their own protocols and cannot reach an arbitrary host at all. The first working client is therefore one of:

- the APK (per-device token in Android Keystore), or
- a small relay on the box that holds the token and translates one chat command per verb, or
- a client that can set headers (`curl` in Termux is the cheapest proof, and needs the token on the phone).

Say this plainly rather than shipping a plan whose step 3 is "point the phone at it": until one of those exists, the
five verbs are reachable by a machine, not by a person holding a phone.

## Who may reach the port (measured 2026-12-05)

Two different controls get conflated here; they are not interchangeable.

**Windows firewall scopes by address, never by user.** There is no such thing as "an ACL so only my user can reach
this host on port 8765". The strongest it can express is the tailnet's CGNAT range:

```powershell
New-NetFirewallRule -DisplayName "manager 8765 tailnet only" -Direction Inbound -Protocol TCP `
  -LocalPort 8765 -RemoteAddress 100.64.0.0/10 -Action Allow
```

**Identity is a tailnet grant, and the default policy is allow-all.** Until a grant narrows `dst` to that node and
`src` to that user, every device of every invited member reaches port 8765 and gets a 401 only because the token still
holds. Defence in depth, not authorisation:

```json
{"grants":[{"src":["autogroup:member"],"dst":["tag:kevin-pc:8765"],"ip":["tcp"]}]}
```

Tailscale also issues a real certificate for `<host>.<tailnet>.ts.net`, so TLS needs no self-signed pinning by the APK;
plain `http://100.x:8765` is inside WireGuard, which is the point of using the tailnet at all.

## State of the rollout (2026-12-05)

| step | state |
|---|---|
manager + token + five verbs, loopback | done, selftest 7/7 PASS, pid alive |
Tailscale on the box | **not installed** - `where tailscale` finds nothing; needs an elevated `winget install --id Tailscale.Tailscale -e` |
Tailscale on the phone, same tailnet | Kevin's step; it is the sign-in that decides disclosure |
Bind to the tailnet address | blocked on the above; `-Address 100.x.y.z` |
Firewall rule scoped to `100.64.0.0/10` | needs the elevated shell |
Tailnet grant narrowed to one user | admin console, not a local step |
Logon task with a 30 s delay | not created |
First client | not decided; see "no client" above |
