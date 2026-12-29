# Analytical report: Queue & Stack Lab

## Scope

This project demonstrates two abstract data structures through deterministic simulations. The print manager models a FIFO work queue. The browser-history manager models a LIFO stack. It does not send files to a printer, fetch URLs or reproduce a complete browser history implementation.

## Runtime behavior

### Print queue

- PRINT "filename" pages parses a filename and a positive integer page count.
- A PrintRequest is created with an immutable filename, page count and timezone-aware UTC submission timestamp.
- The queue appends each request to the right and removes the oldest request from the left.
- PROCESS on an empty queue raises EmptyQueueError; the CLI and GUI translate this into a user-facing message.

### Browser history

- OPEN url ["title"] stores a page. A title is optional; the URL is used as the display name when no title is supplied.
- BACK requires at least two pages. It removes the current page and reports the new current page.
- BACK on an empty or single-entry history raises EmptyStackError.
- URLs are stored as strings. No network request or URL reachability check is performed.

## Architecture

- Queue and Stack are small containers with explicit enqueue/dequeue and push/pop contracts.
- PrintQueueManager and BrowserBackSimulator own domain behavior and expose read-only state needed by the GUI.
- PrintRequest and Page are immutable, slotted dataclasses with validation at construction.
- utils/parsing.py uses shlex to support quoted arguments and returns a typed command object.
- main.py dispatches those command objects with structural pattern matching.
- gui.py is a Tkinter presentation layer. It calls the same domain managers as the CLI and does not implement a second copy of the business rules.

## Correctness and complexity

| Operation | Implementation | Complexity |
|---|---|---|
| Queue enqueue | deque.append | O(1) |
| Queue dequeue | deque.popleft | O(1) |
| Queue peek | read first deque item | O(1) |
| Queue snapshot | copy all queue items | O(n) |
| Stack push | list.append | Amortized O(1) |
| Stack pop | list.pop | Amortized O(1) |
| Stack peek | read final list item | O(1) |
| Stack snapshot | copy all stack items | O(n) |

The queue preserves insertion order. The stack preserves the most recently opened page at its top. A failed operation must not mutate the underlying state.

## Validation and failure handling

- Empty commands and unknown commands are rejected.
- PRINT requires exactly one filename and one positive integer page count. Quoted filenames may contain spaces.
- PROCESS and BACK reject extra arguments.
- OPEN requires a non-empty URL token; an optional title can contain spaces.
- PrintRequest rejects an empty filename, non-integer page counts, non-positive page counts and naive timestamps.
- Page rejects an empty URL and an explicitly empty title.
- Expected domain errors are handled at the CLI and GUI boundaries. Unexpected programming errors are not silently swallowed.

## Verification

The test suite covers FIFO ordering, empty queue behavior, LIFO navigation, empty/single-entry history, quoted command arguments, invalid command forms and CLI output. Ruff checks style and common correctness issues; compileall checks syntax across the Python source.

The GitHub Actions workflow runs the tests and static checks across Python 3.11, 3.12, 3.13 and 3.14. A successful CI run verifies the automated checks, not the appearance of the Tkinter window on every operating system.

## Limitations and extensions

The simulation has no persistence, real printer driver, actual browsing, forward navigation, concurrency, cancellation or priority scheduling. Potential follow-up exercises include a priority queue, browser forward-history model, persistent job store, queue visualizer and complexity comparison between list and deque. Each extension should preserve the original FIFO/LIFO invariants and have tests before UI work.
