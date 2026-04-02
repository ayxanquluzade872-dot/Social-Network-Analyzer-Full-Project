def shortest_path(graph, start, end):
    visited = []
    queue = [(start, 0)]

    while queue:
        node, dist = queue.pop(0)

        if node == end:
            return dist

        if node not in visited:
            visited.append(node)

            for neighbor in graph.get_neighbors(node):
                queue.append((neighbor, dist + 1))

    return -1


def most_popular(graph):
    max_user = None
    max_count = -1

    for user in graph.users():
        count = len(graph.get_neighbors(user))
        if count > max_count:
            max_count = count
            max_user = user

    return max_user


def mutual_friends(graph, u, v):
    friends_u = set(graph.get_neighbors(u))
    friends_v = set(graph.get_neighbors(v))
    return list(friends_u & friends_v)


def recommend(graph, user):
    rec = set()

    for friend in graph.get_neighbors(user):
        for f in graph.get_neighbors(friend):
            if f != user and f not in graph.get_neighbors(user):
                rec.add(f)

    return list(rec)
