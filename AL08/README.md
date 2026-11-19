# AL08: Workshop Access — Traversal and Restricted Routes

Name: [Parker]
Partner(s): [Elijah]
My contribution: [I was not around for Tuesday but I did set up a md file that went over my thoughts on what we were supposed to do. I did my work for Thursday.]
Issued personal case: [A]

## Run

```powershell
py -3.14 main.py
py -3.14 test_assignment.py
```

Final settings: STAGE = 3 and TEST_STAGE = 3 if using the starter switches.

## Work Notes

- Model: [Each listed room is a node, and a listed neighbor is a room that you can go to directly. Since the connections are two-way, both of the rooms should be listed right next to each other.]

- Monday check: [In a copy of the graph, I added MissingHallway to Entrance's connections. The checker reported that it was an unknown room. When I removed it from the copy, the model checked as valid, and the original graph remained unchanged.]

- Traversal: [When marking discovered nodes on enqueue (BFS) prevents it from cycling because "neighbors" already in the discovered set will not be added again to the queue, even when it reaches through multiple pathways.]

- Personal restriction: [With my restriction, the Office room is blocked. So the path is now the following: Entrance -> Reception -> Hallway -> Assembly -> Inspection -> Packing -> Loading. Now due to the longer sequence, the algorithm is able to correctly chooses a path that goes around the blocked room (Office).]

- Collaboration: [I am personally curious as to what what would happen if you did more than just one restriction. Like could I do A and C as a restriction? What would it look like?]

Keep notes brief in your own words; the app/tests contain the detailed evidence.

## Partner Assistance

[I helped Elijah with Monday's checks since he did not know what he was supposed to do for that. I sent him an example of what I did so he could go off of that. I did suggest he change the variable name so it was not a direct copy of mine. Elijah notified me about the personal restrictions which I would not have remembered to do other wise so he really helped with that.]

## AI Assistance
### Monday
I had AI help me with monday's checks. It suggested a different variable name for the room that didn't exist though I do not recall exactly what the name of that variable was. I do know that I changed that variable to "MissingHallway".

### Tuesday
On Tuesday I had AI help go over everything in the folder and help draft an MD file for my partner (Elijah) that went over my thoughts on what we should do for that day. 

### Thursday
On Thursday I had AI go over the assignment to help me catch up on what we were supposed to do and how to do it since I was not around for lecture due to poor sleep the night prior.

[Reserved for instructor feedback.]
