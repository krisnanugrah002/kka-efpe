# search/node.py

class Node:
    def __init__(self, x, y, parent=None):
        self.x = x
        self.y = y
        self.parent = parent  # Untuk backtracking jalur

    def get_pos(self):
        return (self.x, self.y)

    def __eq__(self, other):
        # Membandingkan apakah dua Node itu sama (koordinatnya sama)
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        # Agar Node bisa dimasukkan ke dalam Set/Dictionary
        return hash((self.x, self.y))
    
    # --- PERBAIKAN UTAMA DISINI ---
    def __lt__(self, other):
        # Method "Less Than" (<)
        # Ini memberi tahu Python cara membandingkan dua Node
        # Jika prioritasnya sama, pilih sembarang (misal berdasarkan koordinat)
        return (self.x + self.y) < (other.x + other.y)