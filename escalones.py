def formas_por_escalon(n):
    # dp[i] guardará todas las formas de llegar al escalón i
    dp = [[] for _ in range(n + 1)]

    # Caso base
    dp[0] = [[]]   

    if n >= 1:
        dp[1] = [[1]]
    if n >= 2:
        dp[2] = [[1,1], [2]]

    # Llenar tabla DP desde 3 hasta N
    for i in range(3, n + 1):
        combinaciones = []

        # Desde i - 1  (último paso = 1)
        for f in dp[i - 1]:
            combinaciones.append(f + [1])

        
        for f in dp[i - 2]:
            combinaciones.append(f + [2])

        # Desde i - 3  (último paso = 3)
        for f in dp[i - 3]:
            combinaciones.append(f + [3])

        dp[i] = combinaciones

    return dp


# ---------------- PROGRAMA PRINCIPAL ----------------

N = int(input("Digite la cantidad del escalón final: "))

dp = formas_por_escalon(N)

print("\n----------- RESULTADOS -----------\n")

for i in range(N + 1):
    print(f"Posición ({i}) escalón {i} =", end=" ")

    if i == 0:
        print("Se queda quieto")
        continue

    # Imprimir las combinaciones en formato (1,2,1)
    for forma in dp[i]:
        print(f"({','.join(map(str, forma))})", end=" ")
    print()  # salto de línea

print("\nTotal de formas distintas:", len(dp[N]))
