# Final Part 1 - Applied Algorithm Solutions

Name: [Parker Audetat]

## Run

```powershell
python task_a_badge_scans.py
python task_b_service_routes.py
python task_c_support_ranking.py
python test_part_1.py
```

## Work Notes

- A - Comparison: [how work can grow for each method and the set method's storage tradeoff]

    * Scan method grows O(n^2) because it compares each record against all of the earlier ones. Meanwhile set method grows O(n) with constant-time lookups. The set method trades time for memory by storing seen and reported IDs (or in this case badges).

- B - Route: [what this route optimizes and what the graph does not represent]
    
    * BFS optimizes the path so that it has the fewest connections/hops possible. What is not respresented in the route is the walking times/distances needed to get there.

- C - Repair: [what behavior you corrected and an independent score/check supporting it]

    * I fixed the denominator behavior, it originally used profile_tages but I changed it to use union_tags so scores included unmatched tags like they are supposed too. H0

- C - Limit: [why a high score does not establish support quality or successful resolution]

    * A higher tag score means the resource matches the request's topic. It does not prove the resource is accurate, well-taught, or will actually provide any help to solve the problem.

- Debugging/testing: [one useful observation, correction or check]

    * I checked if paths were reachable by endpoints/length instead of sequences that were exact. I checked this because BFS can find multiple paths that are shorter and valid.

Keep these brief in your own words. Include any additional assumption needed to
understand your work; detailed results stay in the app/tests.

## Assistance

[I used AI to help explain concepts and help bug fixes/errors. I also looked at the practice test and the files included that I did to help me understand what I am supposed to be doing in terms of typing out the code itself.]

## Instructor Comments

### Quality Work

- Both badge-scan approaches produce the required first-repeat order, and the set-based approach tracks seen and already-reported IDs separately.
- The route implementation uses breadth-first search and reconstructs permitted paths. The ranking repair scores the full tag union, considers all candidates before applying the limit, and produces the expected shortlist and weighted scores.
- Your notes explain the scan-versus-set time and storage tradeoff, the fewest-hop objective and its limitation, and why a high tag score does not prove resource quality.

### Suggested Improvements

- Strengthen the tests with exact expected outcomes. In Task A, add triple-repeat and same/different-name identity cases. In Task B, compare complete paths and verify each consecutive connection, blocked-area exclusions, and blocked-input preservation. In Task C, assert the expected IDs and numeric scores; the current truthiness assertions do not check either, and the boundary/preservation test is unfinished.
- Complete the Task C repair note: the `H0` ending is incomplete, and the note does not include the requested independent score/check. State one result such as H04 = 3/5 = 0.6 or H05 = 4/8 = 0.5 and how it confirms the union denominator.
- The run commands in this template fail when executed from `Final_Part_1` because the task files import `Final_Part_1.*`. Use imports consistent with the assignment’s same-folder layout, then rerun the documented commands from that folder.
- Expand the assistance note to identify what the practice/reference files and AI contributed and what you checked or changed after using them. Save the completed student notes as `README.md` in the submission folder.
