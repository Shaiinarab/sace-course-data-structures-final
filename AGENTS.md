<!-- bmad:context -->
<!-- Verified 2026-08-14 against 5675665. Managed by BMad project context; edits inside this block are replaced on refresh. Keep anything that must be preserved outside the markers. -->

## Queue and Stack Simulation

Bilingual Python coursework project with CLI and Tkinter interfaces for queue and stack simulations. Tests import project-root modules directly.

## Where things are

- CLI entrypoint: `main.py`; graphical interface: `gui.py`; queue behavior: `queue_system.py`; stack behavior: `stack_system.py`; tests: `tests/`.

## Running and verifying

- Run tests from the repository root with the root directory importable; running pytest from another directory can fail to resolve `queue_system`.

## Known pitfalls

- Preserve the distinction between queue and stack behavior when editing either interface: print jobs are FIFO, browser navigation is LIFO.

<!-- /bmad:context -->


## Maintainer notes (2026-12-25)

- Keep the project Python-first. Do not add Go, TypeScript or htmx to this coursework repository; they do not teach the stated queue/stack objectives.
- Python support starts at 3.10. Use modern annotations, immutable slotted dataclasses for value records, timezone-aware UTC timestamps and explicit return types.
- Keep command parsing separate from application dispatch. Parsed commands should be typed values, not mixed lists of strings and integers.
- Preserve FIFO for print jobs and LIFO for browser history. The simulation must not access the filesystem, printer devices or network.
- Run pytest, Ruff and compileall before proposing a merge.
- Keep README.md, Docs/Report.md and Docs/Report.Fa.md consistent with the implemented behavior. Do not claim GUI verification unless it has actually been run in a display environment.
- There is currently no wants/ directory. Do not invent completed research tasks; add one only when there is a concrete, owned task to track.
