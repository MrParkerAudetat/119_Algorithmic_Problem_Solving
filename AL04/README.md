# AL04: Search Contracts and Correctness

Name: [Parker]
My contribution: [Since this was an individual assignment, I did everything besides what the AI did which is explained down in the AI assistance section.]

## Run

py -3.14 main.py
py -3.14 test_assignment.py

## Notes

- Linear search checks tickets one at a time. Binary search needs tickets
  sorted by the same key used for the search.
- Binary search misses T401 in the original list because it discards
  part of an unsorted list where T401 happens to be.
- Positions can differ because each position belongs to the list searched.
  For duplicate categories, either matching ticket is acceptable.
- Linear search can check every ticket. Binary search narrows the search,
  but preparing and storing a sorted view also has a cost.

## AI Assistance

I used the built-in AI to help explain, draft, and helped me go over the code to check for anything I may have missed. 

## Instructor Comments

### Quality Work

- Both search functions meet the required result and trace contracts. The tests cover empty and singleton inputs, endpoints, missing IDs, repeated categories, and unchanged ticket data.
- The application shows readable found and missing results, teaching traces, and the deliberate wrong-order binary-search example. The README explains the ordering precondition, view-relative positions, duplicate policy, and the cost of preparing a sorted view.
- AI assistance and the two code changes are disclosed.

### Suggested Improvements

- **C3 — Work Productively:** The submission runs and tests pass, but no AL04 baseline/final progress commits are visible in this repository snapshot. Include the assignment's staged commit history with the submitted repository next time.

- Make the contribution statement more specific by naming the functions and tests you personally wrote or verified, rather than saying you did everything apart from the AI assistance.

## Resubmission comments
* In the main.py file, I edited the `binary_search` definition by renaming `middle` to
`mid`. Also, instead of using an `if` statement next to `comparison < 0:`, I decided to use an `else if` (elif) statement instead. I also ran the tests for `main.py` and `test_assignment`, to make sure that the tests passed successfully. As of the time I am doing this resubmission, I do not remember what else I did.

* I do not what happened this time around but I will make sure the staged commit history is included with the submitted repository.
