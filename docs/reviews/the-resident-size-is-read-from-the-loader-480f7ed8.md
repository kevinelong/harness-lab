# Comment on the row `the-resident-size-is-read-from-the-loader`

- when: 2026-12-14T08:45:41+00:00
- who: desk/kevin
- verb: comment
- row: the-resident-size-is-read-from-the-loader

The branch 84012b7 is finished work; the block is not the tree. Both 00:22 and 00:31 rounds ended at the union because the row's title contains a double quote: git -m took only the word 'merge' and stopped at 'in - not something we can merge' (PowerShell 5.1 native-argument re-quoting; fix is -F tempfile in plan-loop run-plan.ps1:4026, with a quoted-title fixture in test-plan-dispatch.ps1). Do not re-run the row for another 8 minutes: it will end the same way until that lands. The record stays running on purpose - its status is the driver's to write.
