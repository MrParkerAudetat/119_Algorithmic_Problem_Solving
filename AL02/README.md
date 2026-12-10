# README

Name: Parker
Partner(s): Aiden
Shared repository: https://github.com/AidenCanon/AL02-Parker-and-Aiden
My contribution: I typed out the Functions Analysis section and helped with the examinations for the functions and what Big-0 was used. I also helped analyze the Main.py file and Testcase.py file. I typed out the index_lookup function.

## Run

Keep Main.py, Testcase.py, Catalog_Data.py, growth_examples.py,
and any other imported modules together.

```powershell
py -3.14 Main.py
py -3.14 Testcase.py
```

# Work Notes and Reflections

## Functions Analysis

## Function First_ID(records)

This function only examines one item. I believe that it is O of 1 for the reasons of it is a constant of scanning only one ID.

## Function All_IDs(records)

This function examines every ID present in the code. I believe that it is O(n) because it runs through every record available only once.

## Function Ordered_Pairs(records)

This function examines every ID that is present twice and puts them into pairs and visits them. I believe that it is O(n^2) because it's running through the IDs twice and it creating ordered pairs in pairs of two.

## Functions Halving_Sizes(size)

This function halves the number instead of examining the book IDs. It is O(logn) because the size that remains is just about halved for each iteration.

~~This function examines every ID then repeatedly goes through them and reduces the remaining size of them. I believe that it is logarithmic, because it is not constant, linear, nor is it quadratic.~~

## Recommended Approach/Observations

1. For a small catalog and few requests such as this one, a scan is good enough. Best case scenario is O(1) when the first book match. Worst case scenario, is O(N) when the book is last or missing.

~~1. There is no need to create a new index. The index that is given is enough because there are only 4 records so it will not take that long to go through each record, even if it has to be ran multiple times for whatever reason.~~

2. The best approach for requests that repeat would be to create one index and reuse it. This is because the bigger the records are, the more important having an index would be to keep those.

~~2. The best approach would be to create multiple repositories for that because the bigger the records are, the more important having an index would be to keep those.~~

3. Building an index means looking through the books and making a dictionary that connects to each book id thats stored. This takes O(n) time and O(n) extra space. Dictionary can be resued for requests that are repeated. Each lookup takes around O(1) time on average, instead of scanning from the start every time.

~~3. Building an index means looking through the books and making a list that connects to book id thats stored. It's way more convenient (despite taking up additional storage) than it would be compared to not having an index because without an index, it would have to go through every single ID again starting from the first one.~~

## AI Assistance

- I did not use any AI to help write out the index_lookup function.
- We did have AI help reassure our answers when we collaborated for the function and big-O examinations to make sure we were correct. After asking it to verify each one, it told us it was correct.

## Resubmission AI Assistance
- Helped draft/revise my explanations for approach/ovservations.
- Suggested tests for the following: empty catalog, requests that repeated and order for them, records that remained unchanged, and IDs that were duplicated.
- Helped troubleshoot test failures and suggested adding a missing book request to the demo. 
- Suggested code but did not change any thing. I added it and changed it to my liking while also making sure it made sense and worked.
- Ran tests (though I also ran tests to make sure we got the same results.)
- Helped come up with function namees but not all of them were used.

## Instructor's Feedback

### Quality Work

- The lookup tests cover first/last positions and an absent ID, and the demo shows matching results from scan and index paths.

### Suggested Improvements

- Add the required best/worst-case observation and explain index-build cost, storage, and reuse for repeated requests; revise the multiple-repositories recommendation.
- Extend tests to cover empty input, repeated requests/order, unchanged records, and duplicate-ID rejection. Show a clear missing-book result in the demo.
- Note: It is actually better to verify AI-assisted analysis against the code and expected behavior, rather than relying only on AI reassurance.

## Resubmission comments
* I updated the Recommend/Observations section to explain scan costs, index building, and reuse. I kept my old explainations but striked out so you can compare my changes.

* I added tests, for empty input, repeated requests and order, unchanged records, and IDs that duplicate. I also added a missing-book request to the demo.

* I did not think of that at the time but will try to remember to do that from here on out.