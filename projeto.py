# bfs_demo.py
from collections import deque
from typing import Dict, List, Tuple, Optional, Any

def bfs_shortest_path(graph: Dict[str, List[str]],
                      start: str,
                      target: str,
                      trace: bool = False
                      ) -> Tuple[Optional[int], List[str], List[Dict[str, Any]]]:
    """
    Encontra o menor número de passos (arestas) entre start e target em grafo não ponderado.
    Retorna: (distance, path, trace_steps)
      - distance: número de arestas (ou None se não alcancável)
      - path: lista de vértices do start ao target (vazia se não alcancável)
      - trace_steps: lista de snapshots (apenas se trace=True) com a evolução da fila/visited/parent
    """
    if start not in graph or target not in graph:
        return None, [], []

    visited = {start}
    parent = {start: None}
    q = deque([start])
    steps = []

    # snapshot inicial
    if trace:
        steps.append({
            "step": 0,
            "action": "init",
            "queue": list(q),
            "visited": sorted(list(visited)),
            "parent": parent.copy()
        })

    step_counter = 0
    while q:
        current = q.popleft()
        step_counter += 1
        if trace:
            steps.append({
                "step": step_counter,
                "action": "dequeue",
                "node": current,
                "queue": list(q),
                "visited": sorted(list(visited)),
                "parent": parent.copy()
            })

        if current == target:
            # reconstruir caminho
            path = []
            node = target
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()
            distance = len(path) - 1
            return distance, path, steps

        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                q.append(neighbor)
                step_counter += 1
                if trace:
                    steps.append({
                        "step": step_counter,
                        "action": "enqueue",
                        "node": neighbor,
                        "from": current,
                        "queue": list(q),
                        "visited": sorted(list(visited)),
                        "parent": parent.copy()
                    })

    # se esgotou a fila e não achou target
    return None, [], steps


def bfs_component(graph: Dict[str, List[str]],
                  start: str,
                  trace: bool = False
                  ) -> Tuple[List[str], List[Dict[str, Any]]]:
    """
    Retorna todos os nós alcançáveis a partir de 'start' (componente conexo).
    Retorna (order_of_visit, trace_steps).
    """
    if start not in graph:
        return [], []

    visited = {start}
    q = deque([start])
    order = []
    steps = []
    step_counter = 0

    if trace:
        steps.append({
            "step": 0,
            "action": "init",
            "queue": list(q),
            "visited": sorted(list(visited))
        })

    while q:
        cur = q.popleft()
        step_counter += 1
        order.append(cur)
        if trace:
            steps.append({
                "step": step_counter,
                "action": "dequeue",
                "node": cur,
                "queue": list(q),
                "visited": sorted(list(visited))
            })
        for nb in graph.get(cur, []):
            if nb not in visited:
                visited.add(nb)
                q.append(nb)
                step_counter += 1
                if trace:
                    steps.append({
                        "step": step_counter,
                        "action": "enqueue",
                        "node": nb,
                        "from": cur,
                        "queue": list(q),
                        "visited": sorted(list(visited))
                    })
    return order, steps


# Exemplo de uso / demo
if __name__ == "__main__":
    # grafo exemplo (cidades)
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"]
    }

    # Exemplo: menor número de passos de A até F com trace
    distance, path, trace_steps = bfs_shortest_path(graph, "A", "F", trace=True)

    print("=== Busca em Largura (BFS) - Exemplo ===")
    if distance is None:
        print("Não existe caminho de A até F.")
    else:
        print(f"Menor número de passos de A até F: {distance}")
        print("Caminho:", " -> ".join(path))
    print("\nEvolução passo-a-passo (resumo):")
    for s in trace_steps:
        # impressão simples e legível
        if s["action"] == "init":
            print(f"[{s['step']:02d}] init: queue={s['queue']}, visited={s['visited']}")
        elif s["action"] == "dequeue":
            print(f"[{s['step']:02d}] DEQUEUE {s['node']}: queue={s['queue']}, visited={s['visited']}")
        elif s["action"] == "enqueue":
            frm = s.get("from", "?")
            print(f"[{s['step']:02d}] ENQUEUE {s['node']} (from {frm}): queue={s['queue']}, visited={s['visited']}")