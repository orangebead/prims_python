from classes import Graph

def test_hamiltonian_cycle():
    print("Testing Hamiltonian Cycle...")

    # Case 1: Hamiltonian Graph (A square with diagonals, or just a cycle)
    g1 = Graph(4)
    g1.add_edge(0, 1, 1)
    g1.add_edge(1, 2, 1)
    g1.add_edge(2, 3, 1)
    g1.add_edge(3, 0, 1)
    
    print("\nGraph 1 (Square Cycle):")
    cycle1 = g1.hamiltonian_cycle()
    if cycle1:
        print("Cycle found:", cycle1)
        assert len(cycle1) == 5
        assert cycle1[0].id == cycle1[-1].id
    else:
        print("No cycle found (Unexpected for G1)")

    # Case 2: Non-Hamiltonian Graph
    g2 = Graph(4)
    g2.add_edge(0, 1, 1)
    g2.add_edge(0, 2, 1)
    g2.add_edge(0, 3, 1)
    
    print("\nGraph 2 (Star Graph):")
    cycle2 = g2.hamiltonian_cycle()
    if cycle2:
        print("Cycle found (Unexpected for G2):", cycle2)
    else:
        print("No cycle found (Expected for G2)")

    # Case 3: Disconnected Graph
    g3 = Graph(4)
    g3.add_edge(0, 1, 1)
    g3.add_edge(2, 3, 1)
    
    print("\nGraph 3 (Disconnected):")
    cycle3 = g3.hamiltonian_cycle()
    if cycle3:
        print("Cycle found (Unexpected for G3):", cycle3)
    else:
        print("No cycle found (Expected for G3)")

if __name__ == "__main__":
    test_hamiltonian_cycle()
