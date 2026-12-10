# AL03: Ticket Registry, Queue, and Undo

Name: Parker
Partners: Ty
Shared repository: https://github.com/MrParkerAudetat/119_Algorithmic_Problem_Solving_ALO3
My contribution: I helped develop the ticket application and added the processing and undo demonstration and queue-repair and rejected-action tests with Copilot guidance. I ran the tests and checked the displayed processing and undo sequence.

## Run

Keep main.py, test_assignment.py, ticket_data.py, ticket_display.py,
console_style.py, and any other imported modules together.

```powershell
py -3.14 main.py
py -3.14 test_assignment.py
```

## Operation Comparison

One short reason per row is enough. Compare list and dictionary behavior;
do not implement every operation twice or maintain two live stores.

| Operation                    | Representation fit / reason                                                                                                                                                                                                                                                                                                                               |
| ---------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Find one ticket by ID        | Using a dictionary would be quicker to use because the user could just look up the ticket they want with its ID (for example ticket_id_28). Meanwhile if they were to use a list, it would be slower because it would have to go through 27 different IDs before it got to ticket_id_28.                                                                  |
| Update one ticket's priority | Using a dictionary behavior would make updating a ticket's priority quicker because the user can directly search for the specific ID they want to update. But if a list behavior were to be used, it would have to be through all the other IDs before it could land on the specific ID the user would want (for example 28), making it a slower process. |
| Select tickets in a category | There really is no difference because regardless of which one were used because the user would have to check each ticket.                                                                                                                                                                                                                                 |

## Work Notes and Reflections

Append brief observations, debugging challenges, changes, and learnings.

- Processing and undo: Processing T301 and T302 followed by undo returns T302 to the waiting list while T301 stays completed.
- Contract or snapshot learning: A saved category report keeps its original copied records even when live tickets change.

These can be short bullets, not an essay or separate evidence document.

## Assistance

Copilot helped explain the program, fix display and main2.py errors (though I typed the code in), and draft tests and documentation. I checked the processing and undo output and ran all the tests to make sure they ran successfully.

## Instructor Comments

### Quality Work

- `build_registry` copies records and rejects duplicate IDs, and your comparison notes recognize why a dictionary suits ID lookup and updates.

- Your named partner matches the planned AL03 group.

### Suggested Improvements

- **Score context (23/48):** The main deductions are substantive: Implementation and testing (T3) and Observable behavior (T5) each received 1/4 because the required ticket workflow is incomplete and does not meet the test contract.

  - I completed the ticket workflow, expanded the tests, and updated the demonstration to show both processing and undo.


- **What is working:** `build_registry` makes record copies and rejects duplicate IDs. `update_priority`, `filter_by_category`, and your comparison notes show partial understanding of the registry and why dictionaries help with ID lookup and updates.

  - I kept these functions and added checks showing that saved reports remain independent of live ticket changes.


- **Implementation and testing (T3, 1/4):** `test_demo.py` imports `repair_queue` and `cancel_ticket` from `main.py`, but neither function is defined there, so the test file fails during import. Also, `list_scan` returns `(record, inspected)` although the tests expect a record or `None`. `indexed_lookup` loops over its input rather than using a dictionary key; when the test passes a registry dictionary, it iterates over string IDs and fails instead of looking up a ticket. The required undo behavior is also absent from `main.py`.

  - The current code defines queue repair, cancellation, and undo. `scan_lookup` returns a record or `None`, and `indexed_lookup` using dictionary lookup. I added repair and rejected-action tests and ran `test_demo.py` (renamed to `test_assignment.py`) successfully.


- **Observable behavior (T5, 1/4):** The E01–E03 equipment-loan example in `main.py` does not demonstrate the required T301+ ticket workflow, including queue repair, cancellation, and undo. Replace or separate that example and show the required behavior running against the assignment's ticket data.

  - The active demonstration now uses the supplied tickets, shows both queue repair and cancellation, processes T301 and T302 (and undoes T302). The old equipment example is commented out because I wanted to keep it just in case.


- **Other partial-credit criteria:** Your comparison correctly notes that dictionaries suit ID lookup and updates, while category selection still checks each ticket. To make the remaining evidence clearer, identify the functions you actually contributed—the README currently says you do not remember which ones—and make the contribution and reflection notes match the final code. The current equipment-to-ticket claim conflicts with the E01–E03 example.

  - I updated my contribution and reflection notes to describe the processing and undo demonstration and the tests I added with Copilot guidance.


- **Critical handoff process:** As I mentioned previously, before continuing after a partner switch, commit and push the agreed implementation, then pull the latest version into the next working copy. Keep the shared and personal copies synchronized; do not let an unintended code fork persist through later handoffs or submission.

  - When we edited our code in our own personal files but then edited the files in Github, hence why there is no commit, push, or pull history. Which was not how we were expected to do it.


- The import names also differ in capitalization (`Ticket_data.py` versus `ticket_data.py`). Windows may hide this difference, but other environments may not. Keep module names consistent; this portability concern is separate from the functional issues above and was not the basis for the score deductions.

  - The imports and current run instructions now use the lowercase filename `ticket_data.py`. 


- **Next steps:** Reconcile this copy with the agreed, tested AL03 version; ensure the application and tests use the same synchronized files; run `py -3.14 test_demo.py`; and update the README so its commands and contribution notes match the verified submission.

  - I renamed the test file to `test_assignment.py`, ran it successfully, and updated the run commands and contribution notes.
