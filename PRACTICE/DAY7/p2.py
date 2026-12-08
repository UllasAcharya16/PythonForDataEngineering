log_counts = {}

with open("PRACTICE/DAY7/server.log" , "r") as file:
    for line in file:
        level = line.split()[0]
        
        log_counts[level] = log_counts.get(level, 0) + 1


print(log_counts)