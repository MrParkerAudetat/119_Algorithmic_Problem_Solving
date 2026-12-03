# Algorithms_Paired_Dylan_Parker
# AL09: Explainable Resource Ranking and Integrity

Name: Parker
Partner(s): Dylan
My contribution: [I worked on Stage 1 and Stage 3. Stage 1 I added the shared_count and jaccard function and tested for any potential repeating tags, empty inpyts, no overlaps, and tags missing. Stage 3 I implemented catalog_digest use the supplied seralization helper and SHA-256. I set the app to Stage 3 and connected the stage 2 and 3 tests in the test_assignment. I added additional checks for consistency in digest, reordering of data, title changes, missing tags, and any original data that went unchanged.]

## Run

```powershell
py -3.14 main.py
py -3.14 test_assignment.py
```

The final app runs stage 3, taught Monday, November 30. This one README covers
the full assignment across Weeks 7-8.

## Work Notes

- Representation: [Tags captured the topics instead of the quality of the resource.]
- Scoring/ranking: [LR003 scored a 4/6 with queue weighting, replacing LR002. Which won the equal-score tie by ID.]
- Limits/integrity: [The ranking changed because of the missing tags. A title edit changed just the digest, nothing more. That digest did and does not verify the live change.]
- Learning/debugging: [Fixed test indentation, and for a title-only test, I learned to change the title instead of the ID.]
- Collaboration: [I worked on Stage 1 and added Stage 3 digest and tests. I do not remember asking any questions outside of asking what I missed out on Tuesday.]

Keep these brief in your own words. Detailed evidence stays in your app and tests.

## Assistance

[We used the supplied files from the AL09 repo. I also got assistance from my partner Dylan on Tuesday because I was gone for Tuesday. AI pointed out a title-test type and fixed an indentation that I had missed, suggested tests, and helped explain stage 2 and 3 a bit better.]

## Instructor Comments

### Quality Work

- The ranking and digest functions implement the assignment contracts, and the app and tests pass at stage 3. The tests check expected baseline and weighted results, tie-breaking, input-order invariance, missing tags, unchanged source data, and the title-only digest change.
- Your stage 3 output makes the two independent changes observable: removing LR013's tags changes the recommendations, while editing only its title changes the digest but not recommendation IDs or scores.
- You disclose partner and AI assistance and identify concrete work and revisions, including the corrected title-only test and additional checks.

### Suggested Improvements

- Correct the ranking note: with equal weights, LR002 and LR003 tie at the cutoff, and ascending ID selects LR002. With queues weighted more heavily, their scores differ and LR003 replaces LR002; the ID tie-break is not why that weighted result changes.
- Clarify the limitation note: tags are local topic labels, not measures of resource quality. The digest covers only the selected local metadata fields (ID, title, URL, and tags); it does not verify the live page, source authenticity, or recommendation quality. Replace “That digest did and does not verify the live change” with this precise distinction.