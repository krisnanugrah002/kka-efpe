# settings.py

# --- KONFIGURASI LAYAR ---
# Kita perbesar resolusi sedikit biar luas
WIDTH, HEIGHT = 1000, 650
FPS = 60
TITLE = "Pacman Search With BFS - M_08"

# --- KONFIGURASI GRID/MAZE ---
# Kita kecilkan tile supaya peta muat lebih banyak lorong
TILE_SIZE = 25             
COLS = WIDTH // TILE_SIZE  # Hasilnya akan jadi 40 Kolom
ROWS = HEIGHT // TILE_SIZE # Hasilnya akan jadi 26 Baris

# --- DEFINISI WARNA (R, G, B) ---
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
GREY = (50, 50, 50)
BUTTON_HOVER_COLOR = (50, 50, 255)

# --- KODE IDENTITAS OBJECT ---
EMPTY = 0
WALL = 1
COIN = 2
PACMAN = 3
GHOST = 4

# --- UI & FONT SETTINGS ---
TEXT_COLOR = WHITE
BUTTON_COLOR = BLUE
FONT_NAME = 'arial'