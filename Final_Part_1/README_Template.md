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

[Reserved for instructor feedback.]
