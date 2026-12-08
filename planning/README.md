# Planning: epic and issue drafts

Drafts from `OsdagBridge_Intern_Issue_Register_v2.5_2026-12-07.xlsm`. Nothing here is on GitHub yet.

- `epics.md`: the 18 epics, rewritten
- `import_epics.py`: creates them on GitHub and the board

```
python3 import_epics.py           # dry run: prints what it would create
python3 import_epics.py --apply   # creates them (needs the Epic issue type)
```

Running it twice is safe: epics that already exist are skipped.

The 96 issues come next, as sub-issues of these epics.
