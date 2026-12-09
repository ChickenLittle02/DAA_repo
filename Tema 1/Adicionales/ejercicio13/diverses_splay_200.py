import sys
import math
import random

# Ampliar el límite de recursión de Python para soportar árboles profundos
sys.setrecursionlimit(10000)

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.parent = None

class SplayTree:
    def __init__(self):
        self.root = None
        self.rotation_count = 0
        self.max_op_rotations = 0  # Para registrar el máximo de rotaciones en un solo splay

    def rotate(self, x):
        p = x.parent
        if not p:
            return
        g = p.parent
        
        self.rotation_count += 1
        
        if x == p.left:
            p.left = x.right
            if x.right:
                x.right.parent = p
            x.right = p
            p.parent = x
        else:
            p.right = x.left
            if x.left:
                x.left.parent = p
            x.left = p
            p.parent = x
            
        x.parent = g
        if g:
            if p == g.left:
                g.left = x
            else:
                g.right = x
        else:
            self.root = x

    def splay(self, x):
        while x.parent:
            p = x.parent
            g = p.parent
            if not g:
                self.rotate(x)
            elif (x == p.left and p == g.left) or (x == p.right and p == g.right):
                self.rotate(p)
                self.rotate(x)
            else:
                self.rotate(x)
                self.rotate(x)

    def find(self, key):
        # Medimos las rotaciones específicas de este único acceso (splay)
        initial_rotations = self.rotation_count
        curr = self.root
        while curr:
            if key == curr.key:
                self.splay(curr)
                op_rotations = self.rotation_count - initial_rotations
                if op_rotations > self.max_op_rotations:
                    self.max_op_rotations = op_rotations
                return curr
            elif key < curr.key:
                curr = curr.left
            else:
                curr = curr.right
        return None

# --- CONSTRUCTORES DE ESTADOS INICIALES ---

def build_path(n):
    """Construye camino(n): cada clave k es el hijo izquierdo de k+1."""
    tree = SplayTree()
    nodes = {i: Node(i) for i in range(1, n + 1)}
    for i in range(1, n + 1):
        if i > 1:
            nodes[i].left = nodes[i-1]
            nodes[i-1].parent = nodes[i]
    tree.root = nodes[n]
    return tree

def build_balanced(keys):
    if not keys:
        return None
    mid = len(keys) // 2
    root = Node(keys[mid])
    
    left_node = build_balanced(keys[:mid])
    if left_node:
        root.left = left_node
        left_node.parent = root
        
    right_node = build_balanced(keys[mid+1:])
    if right_node:
        root.right = right_node
        right_node.parent = root
        
    return root

def build_balanced_tree(n):
    tree = SplayTree()
    keys = list(range(1, n + 1))
    tree.root = build_balanced(keys)
    return tree

def build_random_bst_tree(n, seed_val):
    """Construye un árbol aleatorio insertando claves en orden aleatorio."""
    random.seed(seed_val)
    keys = list(range(1, n + 1))
    random.shuffle(keys)
    
    tree = SplayTree()
    for key in keys:
        new_node = Node(key)
        if not tree.root:
            tree.root = new_node
        else:
            curr = tree.root
            while True:
                if key < curr.key:
                    if not curr.left:
                        curr.left = new_node
                        new_node.parent = curr
                        break
                    curr = curr.left
                else:
                    if not curr.right:
                        curr.right = new_node
                        new_node.parent = curr
                        break
                    curr = curr.right
    return tree

# --- EXPERIMENTO PRINCIPAL POR TAMAÑO ---

def run_experiment_for_n(n, num_random_trials=200):
    # 1. Caso Degenerado (camino)
    tree_path = build_path(n)
    for key in range(1, n + 1):
        tree_path.find(key)
    
    res_path = {
        "tipo": "Degenerado (camino)",
        "rotaciones": tree_path.rotation_count,
        "por_acceso": tree_path.rotation_count / n,
        "max_op": tree_path.max_op_rotations
    }

    # 2. Caso Balanceado Perfectamente
    tree_bal = build_balanced_tree(n)
    for key in range(1, n + 1):
        tree_bal.find(key)
        
    res_bal = {
        "tipo": "Balanceado Óptimo",
        "rotaciones": tree_bal.rotation_count,
        "por_acceso": tree_bal.rotation_count / n,
        "max_op": tree_bal.max_op_rotations
    }

    # 3. Múltiples Árboles Aleatorios (200 pruebas)
    total_rot = 0
    total_por_acc = 0.0
    max_por_acc_val = 0.0
    absolute_max_op = 0

    for i in range(num_random_trials):
        # Semilla única para cada prueba aleatoria
        tree_rand = build_random_bst_tree(n, seed_val=50000 + i)
        for key in range(1, n + 1):
            tree_rand.find(key)
        
        rot = tree_rand.rotation_count
        por_acc = rot / n
        
        total_rot += rot
        total_por_acc += por_acc
        
        if por_acc > max_por_acc_val:
            max_por_acc_val = por_acc
        if tree_rand.max_op_rotations > absolute_max_op:
            absolute_max_op = tree_rand.max_op_rotations

    res_rand = {
        "tipo": f"Aleatorios Promedio ({num_random_trials} pruebas)",
        "rotaciones": total_rot / num_random_trials,
        "por_acceso": total_por_acc / num_random_trials,
        "max_por_acceso": max_por_acc_val,
        "max_op": absolute_max_op
    }

    return res_path, res_bal, res_rand

if __name__ == "__main__":
    n_values = [100, 200, 400, 800, 1600, 3200]
    num_trials = 200
    
    print("========================================================================================================")
    print(f" EXPERIMENTO DE INDEPENDENCIA DEL ÁRBOL INICIAL ({num_trials} pruebas aleatorias por cada tamaño n)")
    print(" Secuencia de accesos analizada: acceso estricto de 1 a n")
    print("========================================================================================================")
    print(f"{'n':<6} | {'Tipo de Árbol Inicial':<32} | {'Rotaciones Totales':<18} | {'Por Acceso':<12} | {'Max Op Rot':<12}")
    print("-" * 105)
    
    for n in n_values:
        r_path, r_bal, r_rand = run_experiment_for_n(n, num_random_trials=num_trials)
        
        # Imprimir Degenerado
        print(f"{n:<6} | {r_path['tipo']:<32} | {r_path['rotaciones']:<18.1f} | {r_path['por_acceso']:<12.2f} | {r_path['max_op']:<12}")
        # Imprimir Balanceado
        print(f"{n:<6} | {r_bal['tipo']:<32} | {r_bal['rotaciones']:<18.1f} | {r_bal['por_acceso']:<12.2f} | {r_bal['max_op']:<12}")
        # Imprimir Promedio Aleatorios
        print(f"{n:<6} | {r_rand['tipo']:<32} | {r_rand['rotaciones']:<18.1f} | {r_rand['por_acceso']:<12.2f} | {r_rand['max_op']:<12}")
        print("-" * 105)