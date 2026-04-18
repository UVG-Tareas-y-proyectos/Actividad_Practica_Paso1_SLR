from utils import test_closure

if __name__ == "__main__":
    # Gramática 1: S -> SS+ | SS* | a
    grammar_1 = {
        "S'": [["S"]],
        "S":  [["S", "S", "+"], ["S", "S", "*"], ["a"]]
    }
    
    # Gramática 2: S -> (S) | epsilon
    grammar_2 = {
        "S'": [["S"]],
        "S":  [["(", "S", ")"], ["epsilon"]]
    }
    
    # Gramática 3: S -> L, L -> aL | a
    grammar_3 = {
        "S'": [["S"]],
        "S":  [["L"]],
        "L":  [["a", "L"], ["a"]]
    }

    print("\n" + "="*50)
    print("=== CÁLCULO DE ESTADOS LR(0) (CERRADURAS) ===")
    print("="*50)

    # Pruebas: Calculando los I0
    test_closure("Gramática 1 - Cálculo de I0:", grammar_1, [("S'", ("S",), 0)])
    test_closure("Gramática 2 - Cálculo de I0:", grammar_2, [("S'", ("S",), 0)])
    test_closure("Gramática 3 - Cálculo de I0:", grammar_3, [("S'", ("S",), 0)])

    # Prueba especial: Calculando I3 de la G1 -> Goto(I1, S)
    kernel_I3 = [
        ("S", ("S", "S", "+"), 1), # S -> S . S +
        ("S", ("S", "S", "*"), 1), # S -> S . S *
        ("S", ("S", "S", "+"), 2), # S -> S S . +
        ("S", ("S", "S", "*"), 2)  # S -> S S . *
    ]
    test_closure("Prueba Especial: Gramática 1 - Cálculo de I3:", grammar_1, kernel_I3)