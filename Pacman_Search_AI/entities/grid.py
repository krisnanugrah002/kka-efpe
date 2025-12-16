# entities/grid.py
import pygame
from settings import *

class Grid:
    def __init__(self, map_code='A'):
        self.map_code = map_code
        self.map_data = []
        
        # --- PILIHAN MAP ---
        if map_code == 'A':
            self.create_map_a()
        elif map_code == 'B':
            self.create_map_b()
        elif map_code == 'C':
            self.create_map_c()
        else:
            self.create_map_a() # Default Map A
        
        try:
            self.coin_img = pygame.image.load("assets/coin.png").convert_alpha()
            self.coin_img = pygame.transform.scale(self.coin_img, (TILE_SIZE*0.8, TILE_SIZE*0.8))
        except FileNotFoundError:
            self.coin_img = None

    def create_map_a(self):
        # MAP A: COMPLEX (Manual 40x26)
        self.map_data = [
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1], 
            [1,4,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,2,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1], 
            [1,0,1,1,1,0,1,0,1,1,1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,1,1,1,1,1,0,1,0,1,1,1,0,1,0,1], 
            [1,0,1,0,0,0,1,0,0,0,0,0,1,0,0,1,0,0,0,0,0,0,0,1,0,0,1,0,0,0,0,1,0,0,0,1,0,1,0,1], 
            [1,0,1,0,1,1,1,1,1,1,1,0,1,0,1,1,0,1,1,1,1,1,0,1,1,0,1,0,1,1,1,1,1,1,0,1,0,1,0,1], 
            [1,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1], 
            [1,1,1,1,1,0,1,1,1,0,1,1,1,1,0,1,1,1,0,1,0,1,1,1,0,1,1,1,1,0,1,1,1,0,1,1,1,1,1,1], 
            [1,0,0,0,1,0,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,0,1,0,0,0,0,1], 
            [1,0,1,0,1,0,1,0,1,1,1,0,1,1,1,1,0,1,1,0,1,1,0,1,1,1,1,0,1,1,1,0,1,0,1,0,1,1,0,1], 
            [1,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,1], 
            [1,0,1,1,1,1,1,0,1,0,1,1,1,1,1,1,0,1,1,0,1,1,0,1,1,1,1,1,1,0,1,0,1,1,1,1,1,0,1,1], 
            [1,0,0,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,1], 
            [1,0,1,1,1,1,1,0,1,0,1,0,1,1,1,0,1,1,1,0,1,1,1,0,1,1,1,0,1,0,1,0,1,1,1,1,1,0,1,1], 
            [1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,1], 
            [1,1,1,0,1,1,1,0,1,1,1,1,1,0,1,1,1,0,1,0,1,0,1,1,1,0,1,1,1,1,1,0,1,1,1,0,1,1,1,1], 
            [1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1], 
            [1,0,1,1,1,0,1,1,1,1,1,0,1,1,1,0,1,1,1,1,1,1,1,0,1,1,1,0,1,1,1,1,1,0,1,1,1,0,1,1], 
            [1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,1], 
            [1,1,1,1,1,0,1,0,1,1,1,0,1,0,1,1,1,1,1,0,1,1,1,1,1,0,1,0,1,1,1,0,1,0,1,1,1,1,1,1], 
            [1,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,0,0,0,0,0,0,1], 
            [1,0,1,1,1,1,1,0,1,0,1,1,1,1,1,0,1,1,1,1,1,1,1,0,1,1,1,1,1,0,1,0,1,1,1,1,1,0,1,1], 
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1], 
            [1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1], 
            [1,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,1], 
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1], 
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1] 
        ]

    def create_map_b(self):
        # MAP B: WIDE (DIJAMIN 40 KOLOM DENGAN AUTO-GENERATE)
        # Baris 0: Tembok Penuh
        self.map_data = [[1] * 40] 
        
        # Baris 1: Ghost(4) di Kiri, Koin(2) Tengah, Tembok Kanan
        # Struktur: [1, 4, ...0..., 2, ...0..., 1]
        row1 = [1, 4] + [0]*17 + [2] + [0]*18 + [1]
        self.map_data.append(row1)

        # Pola Berulang (Lorong Panjang)
        # Baris 2 - 23
        for i in range(22):
            if i == 9: # Baris Pacman Start (di tengah)
                # [1, ...0..., 3, ...0..., 1]
                row = [1] + [0]*18 + [3] + [0]*18 + [1]
            elif i % 4 == 0: # Sekat Horizontal
                # [1, 0, 1, 1... 0, 1]
                row = [1, 0] + [1]*36 + [0, 1]
            elif i % 2 == 0: # Jalan Biasa
                row = [1] + [0]*38 + [1]
            else: # Banyak tiang
                # [1, 0, 1, 0, 1, 0 ...]
                row = [1]
                for k in range(19): row.extend([0, 1])
                row.append(1)
            self.map_data.append(row)

        # Baris 24: Koin Kiri Kanan
        row_last = [1, 2] + [0]*36 + [2, 1]
        self.map_data.append(row_last)
        
        # Baris 25: Tembok Bawah
        self.map_data.append([1] * 40)

    def create_map_c(self):
        # MAP C: THE CAGE (DIJAMIN 40 KOLOM)
        self.map_data = [[1] * 40] # 0
        
        # Baris 1: Ghost
        row1 = [1, 4] + [0]*36 + [1, 1]
        self.map_data.append(row1)

        # Isi Tengah (Labirin Kotak)
        for i in range(2, 23):
            if i == 11: # Pacman Start
                row = [1] + [0]*18 + [3] + [0]*18 + [1]
            elif i % 2 == 0: # Lorong
                row = [1] + [0]*38 + [1]
            else: # Tembok selang seling
                row = [1]
                for k in range(9): row.extend([0, 0, 1, 1])
                row.extend([0, 0, 1])
                self.map_data.append(row)
                continue
            self.map_data.append(row)
        
        # Baris 23: Koin (Total 3 biji sebar)
        row_coin = [1, 2] + [0]*17 + [2] + [0]*17 + [2, 1]
        self.map_data.append(row_coin)
        
        # Padding Bawah (2 baris tembok)
        self.map_data.append([1]*40)
        self.map_data.append([1]*40)

    def draw(self, screen):
        for row_index, row in enumerate(self.map_data):
            for col_index, tile in enumerate(row):
                x = col_index * TILE_SIZE
                y = row_index * TILE_SIZE
                
                if tile == WALL:
                    pygame.draw.rect(screen, BLUE, (x, y, TILE_SIZE, TILE_SIZE))
                    pygame.draw.rect(screen, (0,0,100), (x, y, TILE_SIZE, TILE_SIZE), 1)
                
                elif tile == COIN:

                    if self.coin_img:
                        img_rect = self.coin_img.get_rect(center=(x + TILE_SIZE//2, y + TILE_SIZE//2))
                        screen.blit(self.coin_img, img_rect)
                    else:
                        center = (x + TILE_SIZE // 2, y + TILE_SIZE // 2)
                        pygame.draw.circle(screen, YELLOW, center, TILE_SIZE // 3)
                        
    def draw_path(self, screen, path):
        if not path:
            return
        for (x, y) in path:
            rect_x = x * TILE_SIZE
            rect_y = y * TILE_SIZE
            s = pygame.Surface((TILE_SIZE, TILE_SIZE))
            s.set_alpha(100)
            s.fill(GREEN)
            screen.blit(s, (rect_x, rect_y))
            pygame.draw.rect(screen, GREEN, (rect_x, rect_y, TILE_SIZE, TILE_SIZE), 1)

    def is_wall(self, x, y):

        if 0 <= y < len(self.map_data):
            row_len = len(self.map_data[y])
            if 0 <= x < row_len:
                return self.map_data[y][x] == WALL
        return True # Default Tembok jika error

    def find_player_start(self):
        for row_index, row in enumerate(self.map_data):
            for col_index, val in enumerate(row):
                if val == PACMAN: return col_index, row_index
        return 1, 1

    def find_ghost_start(self):
        for row_index, row in enumerate(self.map_data):
            for col_index, val in enumerate(row):
                if val == GHOST: return col_index, row_index
        return 1, 1 

    def eat_coin(self, x, y):
        if 0 <= y < len(self.map_data):
            if 0 <= x < len(self.map_data[y]): # Safety check
                if self.map_data[y][x] == COIN:
                    self.map_data[y][x] = EMPTY 
                    return True
        return False

    def get_coin_count(self):
        count = 0
        for row in self.map_data:
            count += row.count(COIN)
        return count