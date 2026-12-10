import time
import random
import matplotlib.pyplot as plt

def mochila_dp(w, v, W):
    """Implementación clásica de la mochila por programación dinámica."""
    n = len(w)
    T = [[0] * (W + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for c in range(W + 1):
            T[i][c] = T[i-1][c]
            if w[i-1] <= c:
                T[i][c] = max(T[i][c], T[i-1][c - w[i-1]] + v[i-1])
    return T[n][W]

def ejecutar_benchmark():
    n = 40  # Número fijo de objetos
    # Probamos con W = 2^k para k de 4 a 18 (evitando desbordamientos excesivos de memoria en Python)
    k_values = range(4, 19)
    
    bits_list = []
    times_list = []
    
    print(f"Iniciando benchmark con n = {n} objetos...\n")
    print(f"{'k':<6} | {'W = 2^k':<12} | {'bits de W':<10} | {'bits de entrada (b)':<20} | {'tiempo (s)':<12}")
    print("-" * 72)
    
    for k in k_values:
        W = 2**k
        
        # Generamos pesos y valores aleatorios acotados por W
        random.seed(42)  # Garantiza reproducibilidad
        w = [random.randint(1, max(1, W // 2)) for _ in range(n)]
        v = [random.randint(1, 1000) for _ in range(n)]
        
        # Cálculo exacto del tamaño de la entrada en bits (b)
        b_W = W.bit_length()
        b_w_total = sum(wi.bit_length() for wi in w)
        b_v_total = sum(vi.bit_length() for vi in v)
        b_total = b_W + b_w_total + b_v_total
        
        # Medición del tiempo real de ejecución
        inicio = time.perf_counter()
        mochila_dp(w, v, W)
        fin = time.perf_counter()
        
        tiempo_transcurrido = fin - inicio
        
        bits_list.append(b_total)
        times_list.append(tiempo_transcurrido)
        
        print(f"{k:<6} | {W:<12} | {b_W:<10} | {b_total:<20} | {tiempo_transcurrido:<12.6f}")
        
        # Detener si el tiempo supera los 4 segundos para evitar congelar la terminal
        if tiempo_transcurrido > 4.0:
            print("\n[Aviso] Se detiene la ejecución anticipadamente porque el tiempo superó el umbral seguro.")
            break

    # Generación de la gráfica
    plt.figure(figsize=(10, 6))
    plt.plot(bits_list, times_list, marker='o', linestyle='-', color='crimson', linewidth=2, label='tiempo medido, n = 40, W = 2^k')
    plt.title('Tiempo al duplicar W, contra los bits de la entrada', fontsize=13, fontweight='bold')
    plt.xlabel('Tamaño de la entrada en bits ($b$)', fontsize=11)
    plt.ylabel('Tiempo de ejecución (segundos)', fontsize=11)
    plt.grid(True, which="both", ls="--", alpha=0.7)
    plt.legend(fontsize=11)
    plt.tight_layout()
    plt.savefig('Figure_1.png', dpi=140)
    plt.show()

if __name__ == "__main__":
    ejecutar_benchmark()