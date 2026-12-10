# AL07: Greedy Claims and Memoization Evidence

Name: [Parker A]
Partner(s): [Jonah, Aiden]
My contribution: [I was the navigator since I was not a contributor on the repository due to me being absent and they forgot to do that. I helped the driver go through the steps listed on the AL07 strategy and helped them figure out where they were supposed to go next. ]

## Run

```powershell
py -3.14 main.py
py -3.14 main.py --n 5
py -3.14 test_assignment.py
```

The --n option is used after enabling Thursday's stage.

## Work Notes

- Payment finding: With [1, 4, 6] and 8, the largest-first uses [6, 1, 1], but [4, 4] uses less coins. Because of that, largest-first is not always the way to go. With [4, 6] and 8, largest-first is eventually stuck even though [4, 4] works. With [4, 6] and 7, an exact payment does not exist.

- Saved-answer finding: [for n = 20 the overall result is 6,765. The amount of called without saved answers is 21,891, and with saved calls it is 39. By reusing answers, it is able to reduce the amount of work that has to be repeated, though it does require more storage.]

- Pair question/decision: [While working on the project, we talked back and forth and gave ideas to each other.]

## Assistance

[No AI was used.]

## Side Note
I was not able to be a contributor because Aiden was not here to reinvite me after the first time where I forgot to login before I accepted the invite. And Jonah could not invite someone as a contributor.

## Instructor Comments

### Quality Work

- The payment report distinguishes a greedy payment that uses extra coins from one that gets stuck despite an available exact payment, and from an amount with no exact payment.
- `calculate_cached` preserves the Fibonacci answer, counts cache hits, and saves base cases. The n=20 run returned 6765 with 39 calls, 18 hits, and 21 saved inputs, compared with 21,891 uncached calls.

### Suggested Improvements

- **Critical paired handoff:** Commit and push the agreed shared version before each partner handoff, then have the next person pull it before continuing. Verify that each personal submission comes from the same shared baseline. Your note says you could not contribute to the repository; arrange access or instructor help rather than continuing from an unsynchronized copy.


- The documented run commands do not work from this folder: `main.py` imports `AL07.*`, and the submitted test is named `Testassignment.py`, not `test_assignment.py`. Use imports and filenames that match the submitted folder, then verify both commands there. The Thursday test function is also commented out; enable it and check the assigned cache cases before submitting.
- Make the findings specific in your notes: identify the `[1, 4, 6]` / 8 counterexample and what it disproves, distinguish `[4, 6]` / 8 from `[4, 6]` / 7, and explain what the call counts and saved-input count show about reuse versus storage. Replace “the second label proves the greedy strategy does not work” with the narrower conclusion that largest-first is not always optimal.

## Resubmission Comments
* Updated work notes to properly reflect what my findings.

* Assistance from AI was used to help with the two work notes listed up above.

* I was not the creator behind the al07.md file.