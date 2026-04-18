def format_item(item):
    """Pasa de tupla a string y detecta si es reducción o aceptación"""
    lhs, rhs, dot_pos = item
    
    # Manejo de epsilon (derivación vacía)
    if not rhs or rhs == ('epsilon',):
        return f"{lhs} -> .   (Reducción)"
        
    rhs_list = list(rhs)
    rhs_list.insert(dot_pos, '.')
    item_str = f"{lhs} -> {' '.join(rhs_list)}"
    
    # Detectar Aceptación (S' -> S .)
    if lhs == "S'" and dot_pos == len(rhs):
        return f"{item_str}   (Estado de aceptación)"
    
    # Detectar Reducción (A -> alpha .)
    if dot_pos == len(rhs):
        return f"{item_str}   (Estado de reducción)"
        
    return item_str

def test_closure(name, grammar, initial_items):
    """Ejecuta y formatea la salida al estilo del cuaderno/apuntes"""
    from closure import compute_closure
    
    print(f"\n{name}")
    print("-" * 40)
    
    kernel_items, added_items = compute_closure(initial_items, grammar)
    
    print("I = {")
    # 1. Imprimir el Kernel (los ítems base)
    for item in kernel_items:
        print(f"    {format_item(item)}")
        
    # 2. Imprimir las Cerraduras si existen
    if added_items:
        print("    " + "-"*20)
        for item in sorted(added_items):
            print(f"    {format_item(item)}")
        print("  } [CERRADURAS]")
    else:
        print("}")