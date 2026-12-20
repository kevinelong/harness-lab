# Runs 15ball-scoresheet's Node and Go test gates in the current directory.
#
# The devloop entry's former chain `node --test && cd server && go test ./...` was parsed by the driver's gate
# wrapper under Windows PowerShell 5.1, which has no `&&` statement separator: the wrapper died at parse time
# before writing its start marker, so the round blocked `the gate did not finish - the command never started -
# no marker was written` in both the task tree and the master smoke (measured 2026-12-20 11:51-11:53; same chain
# exits 0 by hand in the kept worktree and in main: node 12/12, go test ./... all packages).
$ErrorActionPreference = 'Continue'
node --test
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
Push-Location server
try {
    go test ./...
    $code = $LASTEXITCODE
} finally {
    Pop-Location
}
exit $code
