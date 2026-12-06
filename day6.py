import aoc

connections = {}
for line in aoc.lines(example=False):
    from_id, to_ids = line.split('-')
    to_ids = to_ids.split(',')
    for to_id in to_ids:
        connections.setdefault(from_id, set()).add(to_id)
        connections.setdefault(to_id, set()).add(from_id)

# p1 - calculate middle node
# Calculate the shortest distance between each node pair and look for smallest sum
total_dist = {}
for f in connections.keys():
    # Calculate dijkstra distance with cost 1
    def neighbours(n):
        return [(v, 1) for v in connections[n]]
    dist, prev = aoc.dijkstra(connections, f, neighbours)

    for t in connections.keys():
        total_dist.setdefault(t, 0)
        total_dist[t] += dist[t]

# Determine node with minimal distance to all other nodes
print(min(total_dist.items(), key=lambda x: x[1])[0])
