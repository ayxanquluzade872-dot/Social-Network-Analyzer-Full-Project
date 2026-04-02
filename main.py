from graph import Graph
import algorithms as algo
import json


def load_graph():
    g = Graph()
    with open("data.json") as f:
        data = json.load(f)

    for user in data:
        for friend in data[user]:
            g.add_connection(user, friend)

    return g


graph = load_graph()

print("Users:", graph.users())
