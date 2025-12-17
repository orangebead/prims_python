import classes

graph = classes.Graph(5)
graph.add_edge(0, 1, 2)
graph.add_edge(0, 3, 6)
graph.add_edge(1, 2, 3)
graph.add_edge(1, 3, 8)
graph.add_edge(1, 4, 5)

graph.print_graph()
graph.print_matrix()

mst_vertices, mst_edges = graph.prims()

print("\n" + "=" * 50)
print("MINIMUM SPANNING TREE RESULT:")
print("=" * 50)
print("\nVertices in MST (in order added):")
for vertex in mst_vertices:
    print(f"  {vertex}")

print("\nEdges in MST:")
total_weight = 0
for from_v, to_v, weight in mst_edges:
    print(f"  {from_v.id} -- {to_v.id} (weight: {weight})")
    total_weight += weight

print(f"\nTotal MST Weight: {total_weight}")

print("\n\n" + "=" * 60)
print("TEST CASE 2: Larger Graph")
print("=" * 60)

graph2 = classes.Graph(6)
graph2.add_edge(0, 1, 4)
graph2.add_edge(0, 2, 3)
graph2.add_edge(1, 2, 1)
graph2.add_edge(1, 3, 2)
graph2.add_edge(2, 3, 4)
graph2.add_edge(3, 4, 2)
graph2.add_edge(4, 5, 6)
graph2.add_edge(2, 5, 5)

graph2.print_graph()
graph2.print_matrix()

mst_vertices, mst_edges = graph2.prims()

print("\n" + "=" * 50)
print("MINIMUM SPANNING TREE RESULT:")
print("=" * 50)
print("\nEdges in MST:")
total_weight = 0
for from_v, to_v, weight in mst_edges:
    print(f"  {from_v.id} -- {to_v.id} (weight: {weight})")
    total_weight += weight

print(f"\nTotal MST Weight: {total_weight}")