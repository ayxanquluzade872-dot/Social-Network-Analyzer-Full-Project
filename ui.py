import tkinter as tk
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


def show_users():
    result.set(str(graph.users()))


def find_distance():
    u = entry1.get()
    v = entry2.get()
    d = algo.shortest_path(graph, u, v)
    result.set(f"Distance: {d}")


def popular():
    result.set("Most popular: " + algo.most_popular(graph))


def mutual():
    u = entry1.get()
    v = entry2.get()
    result.set(str(algo.mutual_friends(graph, u, v)))


def recommend_user():
    u = entry1.get()
    result.set(str(algo.recommend(graph, u)))


# GUI
root = tk.Tk()
root.title("Social Network Analyzer")

entry1 = tk.Entry(root)
entry1.pack()

entry2 = tk.Entry(root)
entry2.pack()

tk.Button(root, text="Show Users", command=show_users).pack()
tk.Button(root, text="Shortest Path", command=find_distance).pack()
tk.Button(root, text="Most Popular", command=popular).pack()
tk.Button(root, text="Mutual Friends", command=mutual).pack()
tk.Button(root, text="Recommend", command=recommend_user).pack()

result = tk.StringVar()
tk.Label(root, textvariable=result).pack()

root.mainloop()
