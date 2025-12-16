# search/a_star.py
import heapq
from search.node import Node
from settings import WALL

def heuristic(a, b):
    # Manhattan distance: |x1 - x2| + |y1 - y2|
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def a_star_search(grid, start, goal):
    """
    Mengembalikan JALUR (List) dari start ke goal menggunakan A*.
    Return None jika tidak ada jalan.
    """
    # Priority Queue: menyimpan (f_cost, node)
    # f_cost = g_cost (jarak dari start) + h_cost (estimasi ke goal)
    open_set = []
    start_node = Node(start[0], start[1], parent=None)
    heapq.heappush(open_set, (0, start_node))
    
    # Dictionary untuk menyimpan cost terendah ke suatu titik
    g_costs = { (start[0], start[1]): 0 }
    
    came_from = {} # Untuk rekonstruksi jalur nanti

    while open_set:
        # Ambil node dengan f_cost terendah
        current_f, current_node = heapq.heappop(open_set)
        curr_pos = (current_node.x, current_node.y)

        # Cek apakah sampai goal?
        if curr_pos == goal:
            return reconstruct_path(current_node)

        # Cek Tetangga
        neighbors = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        for dx, dy in neighbors:
            nx, ny = current_node.x + dx, current_node.y + dy
            
            # Cek Tembok
            if grid.is_wall(nx, ny):
                continue
                
            new_g_cost = g_costs[curr_pos] + 1
            
            # Jika nemu jalan lebih pendek ke tetangga ini, atau belum pernah dikunjungi
            if (nx, ny) not in g_costs or new_g_cost < g_costs[(nx, ny)]:
                g_costs[(nx, ny)] = new_g_cost
                priority = new_g_cost + heuristic((nx, ny), goal)
                
                next_node = Node(nx, ny, parent=current_node)
                heapq.heappush(open_set, (priority, next_node))

    return None # Tidak ada jalan

def reconstruct_path(node):
    path = []
    while node:
        path.append((node.x, node.y))
        node = node.parent
    return path[::-1] # Balik urutan