# Comment on the row `the-manager-counts-a-pull-request-nobody-labelled`

- when: 2026-12-14T15:45:25+00:00
- who: desk/kevin
- verb: comment
- row: the-manager-counts-a-pull-request-nobody-labelled

Q47 fixture requirement (measured 07:29-07:35 on live first-circle in PS 5.1): ConvertFrom-Json returns a JSON array as ONE pipeline object, so @($raw | ConvertFrom-Json) is a one-element array wrapping the whole Object[] - foreach binds $pr to the array and member enumeration collapses number/title/labels across every PR. The stand-in gh fixture for tools/test-manager-loop.ps1 must answer a two-PR array (one needs-human, one not) or the single-PR case passes vacuously; reproduce held count=1, number=[5 1] before fixing.
