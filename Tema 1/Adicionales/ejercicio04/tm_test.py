#!/usr/bin/env python3
"""
Simulador y registrador de rastros de la Máquina de Turing para el contador binario.
Analiza la secuencia hasta n = 16 incrementos, mostrando costos acumulados
(Real vs Amortizado) y potencial. El eje X lista cada incremento y las
potencias de 2 se marcan en otro color.
Compatible con Python 3.9+.
"""

def simular_contador_turing(n_incrementos=16):
    # La cinta almacena los bits con el LSB a la izquierda, delimitada por '$'
    cinta = ['$'] + ['0'] + ['$'] * 120
    head = 1
    
    historial = []
    fn_total_real = 0
    fn_total_amortized = 0
    
    # Valor inicial D_0 = 0
    phi_actual = 2 * cinta.count('1')
    historial.append({
        'inc': 0,
        'binario': '0',
        'k_unos': 0,
        'c_i': 0,
        'phi_antes': phi_actual,
        'phi_despues': phi_actual,
        'delta_phi': 0,
        'a_i': 0,
        'total_real': 0,
        'total_amortized': 0
    })
    
    for inc in range(1, n_incrementos + 1):
        head = 1
        state = 'q0'
        c_i = 0
        k_unos = 0
        phi_antes = 2 * cinta.count('1')
        
        while state != 'q2':
            read = cinta[head]
            if state == 'q0':
                if read == '1':
                    cinta[head] = '0'
                    head += 1
                    k_unos += 1
                    c_i += 1
                elif read == '0':
                    cinta[head] = '1'
                    head -= 1
                    state = 'q1'
                    c_i += 1
                elif read == '$':
                    cinta[head] = '1'
                    head -= 1
                    state = 'q1'
                    c_i += 1
            elif state == 'q1':
                if read in ('0', '1'):
                    head -= 1
                    c_i += 1
                elif read == '$':
                    head += 1
                    state = 'q2'
                    c_i += 1
                    
        phi_despues = 2 * cinta.count('1')
        delta_phi = phi_despues - phi_antes
        a_i = c_i + delta_phi
        
        fn_total_real += c_i
        fn_total_amortized += a_i
        
        bits_activos = [x for x in cinta[1:] if x in ('0', '1')]
        val_bin = "".join(bits_activos[::-1]).lstrip('0') or '0'
        
        historial.append({
            'inc': inc,
            'binario': val_bin,
            'k_unos': k_unos,
            'c_i': c_i,
            'phi_antes': phi_antes,
            'phi_despues': phi_despues,
            'delta_phi': delta_phi,
            'a_i': a_i,
            'total_real': fn_total_real,
            'total_amortized': fn_total_amortized
        })
        
    return historial

def main():
    n = 16
    print(f"[*] Ejecutando simulación de la Máquina de Turing para n = {n} incrementos...")
    rastros = simular_contador_turing(n)
    
    print("\n" + "="*98)
    print(f"{'Inc (#)':<8} {'Binario':<10} {'k (unos)':<10} {'c_i':<6} {'Real Acum (∑c)':<16} {'Φ(antes->desp)':<16} {'Amort Acum (∑a)':<16}")
    print("="*98)
    
    for r in rastros[1:]:
        rango_phi = f"{r['phi_antes']}->{r['phi_despues']}"
        print(f"{r['inc']:<8} {r['binario']:<10} {r['k_unos']:<10} {r['c_i']:<6} {r['total_real']:<16} {rango_phi:<16} {r['total_amortized']:<16}")
        
    ultimo = rastros[-1]
    print("\n" + "="*98)
    print(f"[Resumen Final n={n}]")
    print(f" - Costo Real Total (∑ c_i): {ultimo['total_real']} pasos")
    print(f" - Costo Amortizado Total (∑ a_i = 4n): {ultimo['total_amortized']} pasos")
    print(f" - Potencial Final Φ_{n}: {ultimo['phi_despues']} (ΔΦ global = {ultimo['phi_despues']} - 0 = {ultimo['phi_despues']})")
    print(f" - Verificación telescópica: ∑c_i + Φ_{n} - Φ_0 = {ultimo['total_real']} + {ultimo['phi_despues']} = {ultimo['total_real'] + ultimo['phi_despues']} = ∑a_i")

    # Generación de la gráfica con Matplotlib
    try:
        import matplotlib.pyplot as plt
        
        incs = [r['inc'] for r in rastros]
        cum_real = [r['total_real'] for r in rastros]
        cum_amort = [r['total_amortized'] for r in rastros]
        phis = [r['phi_despues'] for r in rastros]

        # 1 = 2^0 también es potencia de 2
        powers = [p for p in (1, 2, 4, 8, 16) if 1 <= p <= n]
        power_color = '#e07a00'

        def marcar_eje(ax):
            ax.set_xticks(range(0, n + 1))
            ax.set_xlim(-0.4, n + 0.4)
            for label in ax.get_xticklabels():
                if int(label.get_text()) in powers:
                    label.set_color(power_color)
                    label.set_fontweight('bold')
            for p in powers:
                ax.axvline(p, color=power_color, linewidth=1, alpha=0.35, zorder=0)

        # Gráfica de costos: cota 4n
        fig, ax = plt.subplots(figsize=(12, 4.8))
        ax.plot(incs, cum_real, marker='o', color='crimson', linewidth=2, label='Costo real acumulado (∑ c_i)', zorder=2)
        ax.plot(incs, cum_amort, color='blue', linestyle='--', linewidth=2, label='Cota del costo amortizado (4n)', zorder=2)
        ax.set_ylim(-3, 78)
        ax.annotate(
            '4n = 64',
            xy=(n, cum_amort[-1]),
            xytext=(11.4, 70),
            textcoords='data',
            color='blue',
            fontsize=11,
            fontweight='bold',
            arrowprops={'arrowstyle': '->', 'color': 'blue', 'lw': 0.8},
        )
        ax.scatter(
            powers,
            [cum_real[p] for p in powers],
            s=70, color=power_color, zorder=3, label='Incremento potencia de 2'
        )
        ax.set_title('Costos acumulados hasta n = 16: real frente a amortizado')
        ax.set_xlabel('Número de incremento (i)')
        ax.set_ylabel('Pasos acumulados')
        marcar_eje(ax)
        ax.legend()
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        fig.savefig('turing_costos_4n.png', dpi=140)
        plt.close(fig)

        # Gráfica del potencial
        fig, ax = plt.subplots(figsize=(12, 4.8))
        ax.plot(incs, phis, marker='s', color='forestgreen', linewidth=2, label='Potencial Φ(D) = 2u', zorder=2)
        ax.scatter(
            powers,
            [phis[p] for p in powers],
            s=70, color=power_color, zorder=3, label='Incremento potencia de 2'
        )
        ax.set_title('Evolución del potencial Φ hasta n = 16')
        ax.set_xlabel('Número de incremento (i)')
        ax.set_ylabel('Valor de Φ')
        marcar_eje(ax)
        ax.legend()
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        fig.savefig('turing_potencial_16.png', dpi=140)
        plt.close(fig)
        print("\n[*] Gráficas guardadas: 'turing_potencial_16.png' y 'turing_costos_4n.png'.")
    except ImportError:
        print("\n[i] Nota: Instala 'matplotlib' (pip install matplotlib) si deseas generar la gráfica en imagen.")

if __name__ == '__main__':
    main()