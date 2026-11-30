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

[Reserved for instructor feedback.]