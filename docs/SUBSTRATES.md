# The substrate before the abstraction - our equivalents, and five review questions

Written 2026-11-18 after a DevOps "learn X before Y" list (Linux before Docker, TCP/IP before load balancers) was read
against our own work. The principle is right and it is cheap; the *list* is not portable, because our substrates are not
theirs. This page is the portable half: what each of their lines maps to here, and five questions that have caught real
defects. The rule itself lives in `~/.omp/agent/AGENTS.md` ("The substrate before the abstraction over it"); this page is
the working form, tested against a week of failures.

## Why it is worth a page

Every failure in the week of 2026-11-16 sat **one layer below the tool in use**:

| the symptom | the substrate under it |
|---|---|
| a 0.6-0.9 s freeze on clicking one button | the **message loop** - work done on the UI thread |
| 1,150 ms per PNG against 115 ms for the same pixels | **GDI+'s global lock** - the library serialises every decode |
| 1,319 accidental `pub` items in a new library | the **crate boundary** - visibility is an API, not a comment |
| a credential stealer inside a package | Python's **startup contract** - `.pth` executes at interpreter start |
| a pack named `TQ2_0` that a stock build cannot read | **fork-private ggml type 144** - a name is not a type |
| two 15 GiB model servers alive after a "successful" kill | **a service pid is the wrapper, not the process tree** |

None of those was a hard bug. Each was a tool telling us what it thought happened while the substrate decided otherwise.

## Their line, and ours

| their "learn before" | our equivalent |
|---|---|
| Linux before Docker | **Win32 before any framework**: message loop, GDI, handles, who runs where |
| Bash before Ansible | **the shell's own parsing before the wrapper**: quoting, `//` vs `/` flags, where a `cd` actually lands |
| Networking before Kubernetes | **filesystem identity before any cache**: size + mtime + inode, never a name |
| Git before CI/CD pipelines | **the worktree/branch model before the automation**: `--cwd`, probe branches, two writers |
| TCP/IP before load balancers | **the memory contract before the engine**: commit vs physical vs VRAM vs the WDDM shared segment, and **declared vs granted** |
| YAML before Helm charts | **the file format before the loader**: types, shards, which type is private to a fork |
| Containers before orchestration | **the module boundary before the refactor** |
| SSH before remote automation | **process trees and handles before a "service" abstraction** |
| **Logs before monitoring tools** | naming what happened, and keeping test noise out of the evidence |
| Firewalls before cloud security | **supply-chain primitives before agents**: import/startup hooks, provenance, pinned versions |

## Five review questions

Each earned by a case, and each answerable in a review without running anything.

1. **Is this a test of the path, or of a name?** A test that resolves a module/function and asserts its shape can pass while
   the feature is removed. Three checker defects were found in one instrument in a day, and a duplicated `#[test]` would
   have tested nothing at all.
2. **Does this number carry its conditions?** Numerator, build, cap, switches. "Up to 20x", a rate with no build, or a
   dashboard readout is not a measurement: `--resident-budget-gib 16` was granted 5.29-10.18 GiB, and a tool's own memory
   readout differed from the driver's by 4x.
3. **Is this "didn't run" or "ran and was wrong"?** A truncated scan reported **0 hits**; a `max_tokens` cap looks like
   compliance; a flag the tool silently ignores looks like a default. Print the evidence, do not infer the outcome.
4. **Have we met this tool's own failure modes?** A stale binary made a shipped feature look missing; a launcher's default
   pointed at the old build; a flag was eaten by the shell before the program saw it. Name them before automating anything.
5. **Is this capability already here, as an arm we can measure?** 2026-11-19: after diagnosing that tile decoding was slow
   on 6 MB photographs, the plan was to add a JPEG-at-1/8 decoder and an EXIF-thumbnail reader - and both already existed
   as `DecodeMode` arms (`dct`, `exif`, `exif+dct`) behind an environment switch, with the fast one **not** the default.
   The work was a measurement and a one-line default, not a decoder. The check is cheap: grep the codebase for the
   alternatives you are about to write (`DecodeMode`, `IIMAGE_DECODE`, the switch names) and read what the table beside them
   already says. A default is the one setting nobody chooses, so a measured arm that loses to the default is a defect, not a
   preference.

6. **Have we looked at the artifact?** Nearly every defect that week fell out of *looking* at a PNG, a JSON, or a log line,
   not out of reasoning about them - and two of the "unreachable" findings were an instrument's resolution, not the code's.

## How to use it

In a brief or a review, a claim that quotes this page should name the row it satisfies ("substrate: filesystem identity -
the cache key is size+mtime, not the name"), so "be careful with caching" becomes a check rather than an opinion - the same
convention `UX-EXPECTATIONS.md` uses for user-facing behaviour.
