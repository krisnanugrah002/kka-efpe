# entities/ghost.py
import pygame
import random
from settings import *

class Ghost:
    def __init__(self, game, grid_x, grid_y, id_number):
        self.game = game
        self.grid_x = grid_x
        self.grid_y = grid_y
        self.id = id_number # Untuk membedakan hantu 1, 2, dst (opsional)
        
        # Posisi Pixel
        self.x = (grid_x * TILE_SIZE) + (TILE_SIZE // 2)
        self.y = (grid_y * TILE_SIZE) + (TILE_SIZE // 2)
        
        #Path gambar ghost sesuai ID, setiap ghost memiliki warna (gambar) yang berbeda.
        image_path = f"assets/ghost_{self.id}.png" 

        try: #Load gambar ghost sesuai ID
            self.image = pygame.image.load(image_path).convert_alpha()
        except FileNotFoundError: #Jika tidak ada, pakai default (red tile)
            print(f"WARNING: {image_path} tidak ditemukan, pakai default.")
            try:
                self.image = pygame.image.load("assets/ghost_0.png").convert_alpha()
            except:
                self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
                self.image.fill(RED)
        self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE)) #Sesuaikan ukuran asset gambar dengan TILE_SIZE


        # --- LOGIKA GERAK RANDOM (EASY) ---
        self.direction = (0, 0) # (dx, dy)
        self.move_timer = 0
        self.move_delay = 200 # Kecepatan gerak (makin kecil makin cepat)
        
        # Mulai dengan arah random
        self.randomize_direction()

    def randomize_direction(self):
        # Pilihan arah: Atas, Bawah, Kiri, Kanan
        opsi = [(0, -1), (0, 1), (-1, 0), (1, 0)]
        self.direction = random.choice(opsi)

    def update(self):
        current_time = pygame.time.get_ticks()
        
        # Cek apakah sudah waktunya gerak?
        if current_time - self.move_timer > self.move_delay:
            self.move_timer = current_time
            
            dx, dy = self.direction
            next_x = self.grid_x + dx
            next_y = self.grid_y + dy
            
            # Cek Tabrakan Tembok
            if not self.game.grid.is_wall(next_x, next_y):
                # Kalau aman, maju!
                self.grid_x = next_x
                self.grid_y = next_y
            else:
                # Kalau nabrak tembok, cari arah baru!
                self.randomize_direction()

            # Update posisi Pixel (untuk rendering)
            self.x = (self.grid_x * TILE_SIZE) + (TILE_SIZE // 2)
            self.y = (self.grid_y * TILE_SIZE) + (TILE_SIZE // 2)

    def draw(self, screen):
        draw_x = self.x - (TILE_SIZE // 2)
        draw_y = self.y - (TILE_SIZE // 2)
        
        screen.blit(self.image, (draw_x, draw_y))