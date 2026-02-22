from collections import deque

# Tree Node

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.ch = []

# BFS Traversal

def bfs_search(start_node, end_node):
    queue = deque([start_node])
    visited = set()
    step = 1

    print("\nStarting Queue:", [node.value for node in queue])
    print("-" * 50)

    while queue:
        print(f"\nNumber of Step: {step}")

        current = queue.popleft()
        print("Visited:", current.value)

        if current.value == end_node:
            print("\n ReachedDestination")
            return

        visited.add(current)

        if current.ch:
            print("Adding children to queue:",
                  [child.value for child in current.ch])

        for child in current.ch:
            if child not in visited:
                queue.append(child)

        print("Queue now:", [node.value for node in queue])
        print("-" * 10)

        step += 1

    print("\nDestination Not Found")


# Tree

africa = TreeNode("Africa")
bangladesh = TreeNode("Bangladesh")
colombo = TreeNode("Colombo")
dublin = TreeNode("Dublin")
egypt = TreeNode("Egypt")
france = TreeNode("France")
germany = TreeNode("Germany")
hongkong = TreeNode("Hong Kong")
india = TreeNode("India")
japan = TreeNode("Japan")
kuala = TreeNode("Kuala Lumpur")
laos = TreeNode("Laos")
mexico = TreeNode("Mexico")
netherlands = TreeNode("Netherlands")

africa.ch = [bangladesh, colombo, dublin]
bangladesh.ch = [egypt, france]
colombo.ch = [germany]
dublin.ch = [hongkong, india]
egypt.ch = [japan]
france.ch = [kuala]
hongkong.ch = [laos, mexico]
india.ch = [netherlands]
nodes = {
    "Africa": africa,
    "Bangladesh": bangladesh,
    "Colombo": colombo,
    "Dublin": dublin,
    "Egypt": egypt,
    "France": france,
    "Germany": germany,
    "Hong Kong": hongkong,
    "India": india,
    "Japan": japan,
    "Kuala Lumpur": kuala,
    "Laos": laos,
    "Mexico": mexico,
    "Netherlands": netherlands
}


# Getting Inputs from User

start_name = input("Enter the Country that you want to start from: ")
end_name = input("Enter the Country you want to reach: ")

if start_name in nodes:
    bfs_search(nodes[start_name], end_name)
else:
    print("Enter valid country name for starting point")