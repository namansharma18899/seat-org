
if __name__=="__main__":
    k = 3 # (2 windows open)
    people = ["alice", "bob", "carol", "dave", "eve", "steave", "eron" ]
    curr_window = 0
    while(len(people)> 0):
        person = people.pop(0)
        window_alloted = curr_window % k
        print(f"Window {window_alloted} -> {person}")
        curr_window+=1
