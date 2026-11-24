# Programa 8.25: Navegando listas a partir do tipo do seus elementos - Página 258

L = ["a", ["b", "c", "d"], "e"]

for c in L:
    if isinstance(c, str):
        print(c)
    else:
        print("Lista: ", end="")
        for cc in c:
            print(f" {cc}", end="")
        print()
