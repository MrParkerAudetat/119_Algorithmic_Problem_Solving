# AL06: Beginner-Friendly Summary

## What is the program trying to do?

Imagine a fundraiser with donations stored in different teams and smaller
groups. Some donations have been **received**, while others are only **pledged**.

The program adds up only the money marked `"received"`:

**25 + 40 + 15 = 80 whole dollars**

It calculates that answer in two different ways.

## First, what is a `node`?

A `node` is one piece of the data. It can be:

- An **entry**: one donation, with an amount and status.
- A **group**: a container holding entries, other groups, or both.

Think of a group like a folder that can hold files and other folders.

## The recursive function

**Recursion** means a function calls itself to solve a smaller version of the
same problem.

The `recursive_total` function looks at one node:

- If it's an entry, return its amount if it's received; otherwise return `0`.
- If it's a group, call `recursive_total` on each child and add the answers.

For example, a small group might have a received donation of **15** and a
pledge of **35**. The function gets `15` from the first entry and `0` from the
second. It adds them and returns **15** to the larger group.

This continues until the top-level group has its answer: **80**.

## The iterative function

The iterative function does the same job using a **stack**: a list named
`pending`.

Think of `pending` as a pile of records you still need to check:

1. Take a record off the pile with `pop()`.
2. If it's a received entry, add its amount to `total`.
3. If it's a group, put its children on the pile.
4. Repeat until the pile is empty.

The final `total` is also **80**.

## Why validate first?

`validate_node()` checks whether a record has the required structure and valid
information. It runs **before** checking the status, so even a broken pledge is
reported instead of silently ignored.

## What do `main()` and the tests do?

`main()` chooses the fundraiser, runs both functions on the same data, and
displays their answers.

The tests check more than whether the answers match: they also check the
expected total, empty groups, excluded donations, invalid data, and whether the
original data stays unchanged.

In short: **recursion remembers unfinished work through function calls;
iteration keeps unfinished work in the `pending` list.**
