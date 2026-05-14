A ticket counter has k windows open. People arrive in a queue. When a window is free the next person in the queue gets served. Print the order in which people get their tickets.

Input:
k = 2  (2 windows open)
people = ["alice", "bob", "carol", "dave", "eve", "steave", "eron"]

Output:
Window 1 → alice
Window 2 → bob
Window 1 → carol  (alice done)
Window 2 → dave   (bob done)
Window 1 → eve    (carol done)