# search/bfs.py
from collections import deque
from search.node import Node
from settings import COIN

def bfs_find_path(grid, start_x, start_y):
    """
    Mencari jalur terpendek dari (start_x, start_y) ke KOIN terdekat
    menggunakan Breadth-First Search (BFS).
    """
    # 1. Inisialisasi Queue dan Visited Set
    start_node = Node(start_x, start_y, parent=None)
    queue = deque([start_node])
    visited = set()
    visited.add((start_x, start_y))

    # 2. Loop Algoritma
    while queue:
        current_node = queue.popleft() # Ambil node paling depan (FIFO)
        cx, cy = current_node.x, current_node.y

        # 3. Goal Test: Apakah kita berdiri di atas KOIN?
        # Kita akses map_data langsung dari object grid
        if grid.map_data[cy][cx] == COIN:
            return construct_path(current_node) # KETEMU! Balikkan jalurnya

        # 4. Expand Node (Cek Tetangga: Atas, Bawah, Kiri, Kanan)
        # Urutan: Atas, Kiri, Bawah, Kanan (Prioritas bisa diubah)
        directions = [(0, -1), (-1, 0), (0, 1), (1, 0)] 
        
        for dx, dy in directions:
            nx, ny = cx + dx, cy + dy

            # Cek apakah koordinat valid dan BUKAN TEMBOK dan BELUM dikunjungi
            if not grid.is_wall(nx, ny) and (nx, ny) not in visited:
                visited.add((nx, ny))
                # Buat node baru, catat 'parent' (current_node) agar bisa dilacak balik
                new_node = Node(nx, ny, parent=current_node)
                queue.append(new_node)
    
    return [] # Jika antrian habis dan tidak ketemu koin

def construct_path(node):
    """
    Melacak balik dari Koin ke Start menggunakan pointer 'parent'
    """
    path = []
    while node:
        path.append((node.x, node.y))
        node = node.parent
    return path[::-1] # Dibalik agar urutannya dari Start -> Koin