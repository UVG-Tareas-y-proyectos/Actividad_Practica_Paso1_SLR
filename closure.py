def compute_closure(initial_items, grammar):
    """Calcula la cerradura LR(0) separando el Kernel de los agregados"""
    closure_set = set(initial_items)
    added_items = set() # Usamos set para los agregados también
    changed = True

    while changed:
        changed = False
        for item in list(closure_set):
            lhs, rhs, dot_pos = item
            
            # Si hay algo después del punto y no es epsilon
            if dot_pos < len(rhs) and rhs[dot_pos] != 'epsilon':
                symbol_after_dot = rhs[dot_pos]
                
                # Si es un No-Terminal, metemos sus producciones
                if symbol_after_dot in grammar:
                    for prod in grammar[symbol_after_dot]:
                        new_item = (symbol_after_dot, tuple(prod), 0)
                        
                        if new_item not in closure_set:
                            closure_set.add(new_item)
                            added_items.add(new_item)
                            changed = True
                            
    return initial_items, list(added_items)