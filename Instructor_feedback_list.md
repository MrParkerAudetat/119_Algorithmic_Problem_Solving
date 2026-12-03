# Instructor Feedback List

## AL01
- ~~**Critical handoff process:** Before continuing after a partner switch, commit and push the agreed implementation, then pull the latest version into the next working copy. Keep the shared and personal copies synchronized; do not let an unintended code fork persist through later handoffs or submission.~~
- ~~The AL01 logic matches the partner copies, but your local `main.py` and test file use a package-qualified `ticket_data` import that does not match the files beside them. This is treated as a local-instantiation/import issue and does not reduce the score; keep imports consistent with the submitted layout and verify the personal copy before submitting.~~

## AL02
- Add the required best/worst-case observation and explain index-build cost, storage, and reuse for repeated requests; revise the multiple-repositories recommendation.
- Extend tests to cover empty input, repeated requests/order, unchanged records, and duplicate-ID rejection. Show a clear missing-book result in the demo.
- Note: It is actually better to verify AI-assisted analysis against the code and expected behavior, rather than relying only on AI reassurance.

## AL03
- **Score context (23/48):** The main deductions are substantive: Implementation and testing (T3) and Observable behavior (T5) each received 1/4 because the required ticket workflow is incomplete and does not meet the test contract.
- **What is working:** `build_registry` makes record copies and rejects duplicate IDs. `update_priority`, `filter_by_category`, and your comparison notes show partial understanding of the registry and why dictionaries help with ID lookup and updates.
- **Implementation and testing (T3, 1/4):** `test_demo.py` imports `repair_queue` and `cancel_ticket` from `main.py`, but neither function is defined there, so the test file fails during import. Also, `list_scan` returns `(record, inspected)` although the tests expect a record or `None`. `indexed_lookup` loops over its input rather than using a dictionary key; when the test passes a registry dictionary, it iterates over string IDs and fails instead of looking up a ticket. The required undo behavior is also absent from `main.py`.
- **Observable behavior (T5, 1/4):** The E01–E03 equipment-loan example in `main.py` does not demonstrate the required T301+ ticket workflow, including queue repair, cancellation, and undo. Replace or separate that example and show the required behavior running against the assignment's ticket data.
- **Other partial-credit criteria:** Your comparison correctly notes that dictionaries suit ID lookup and updates, while category selection still checks each ticket. To make the remaining evidence clearer, identify the functions you actually contributed—the README currently says you do not remember which ones—and make the contribution and reflection notes match the final code. The current equipment-to-ticket claim conflicts with the E01–E03 example.
- **Critical handoff process:** As I mentioned previously, before continuing after a partner switch, commit and push the agreed implementation, then pull the latest version into the next working copy. Keep the shared and personal copies synchronized; do not let an unintended code fork persist through later handoffs or submission.
- The import names also differ in capitalization (`Ticket_data.py` versus `ticket_data.py`). Windows may hide this difference, but other environments may not. Keep module names consistent; this portability concern is separate from the functional issues above and was not the basis for the score deductions.
- **Next steps:** Reconcile this copy with the agreed, tested AL03 version; ensure the application and tests use the same synchronized files; run `py -3.14 test_demo.py`; and update the README so its commands and contribution notes match the verified submission.

## AL04
- **C3 — Work Productively:** The submission runs and tests pass, but no AL04 baseline/final progress commits are visible in this repository snapshot. Include the assignment's staged commit history with the submitted repository next time.
- Make the contribution statement more specific by naming the functions and tests you personally wrote or verified, rather than saying you did everything apart from the AI assistance.

## AL05
- **C3 — Work Productively:** The submission runs and tests pass, but no AL05 baseline/integration progress commits are visible in this repository snapshot. Include the Tuesday/Thursday progress history with the submitted repository next time.
- In future contribution notes, identify one or two implementation decisions you made yourself (in addition to describing AI assistance) so your individual work is easier to distinguish.

## AL06
- **C3 — Work Productively:** The submission runs and tests pass, but no AL06 progress or final submission commits are visible in this repository snapshot. Include the required progress history with the submitted repository next time.
- Make the contribution note more specific than “added and removed lines”: name one behavior you changed and one test result you used to verify it. This will make your own contribution easier to distinguish from the AI-generated draft.

## AL07
- **Critical paired handoff:** Commit and push the agreed shared version before each partner handoff, then have the next person pull it before continuing. Verify that each personal submission comes from the same shared baseline. Your note says you could not contribute to the repository; arrange access or instructor help rather than continuing from an unsynchronized copy.
- The documented run commands do not work from this folder: `main.py` imports `AL07.*`, and the submitted test is named `Testassignment.py`, not `test_assignment.py`. Use imports and filenames that match the submitted folder, then verify both commands there. The Thursday test function is also commented out; enable it and check the assigned cache cases before submitting.
- Make the findings specific in your notes: identify the `[1, 4, 6]` / 8 counterexample and what it disproves, distinguish `[4, 6]` / 8 from `[4, 6]` / 7, and explain what the call counts and saved-input count show about reuse versus storage. Replace “the second label proves the greedy strategy does not work” with the narrower conclusion that largest-first is not always optimal.

## AL08
- **Critical paired handoff:** Commit and push the agreed shared version before each partner handoff, then have the next person pull it before continuing. Verify that personal copies remain synchronized so the team does not continue from divergent code.
- Add explicit traversal tests for a disconnected start and an invalid start, and put the purpose docstrings at the start of each required function (`breadth_first` currently has a string after its body; `depth_first` has no active docstring).
- Add a brief model limitation to your README: this graph measures hops, not distance or travel time, and Annex is valid even though it is disconnected. In `AL08.md`, change “26 rooms” to “26 adjacency entries” (13 two-way connections); the supplied graph has 12 rooms.

## AL09