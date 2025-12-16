# entities/pacman.py
import pygame
from settings import *
# KITA HAPUS IMPORT BFS DULU BIAR TIDAK ERROR
# from search.bfs import bfs_find_path 

class Pacman:
    def __init__(self, game, grid_x, grid_y):
        self.game = game
        self.grid_x = grid_x
        self.grid_y = grid_y
        
        # Posisi Pixel
        self.x = (grid_x * TILE_SIZE) + (TILE_SIZE // 2)
        self.y = (grid_y * TILE_SIZE) + (TILE_SIZE // 2)
        self.radius = int(TILE_SIZE * 0.4) 

        # --- LOAD SPRITESHEET ---
        spritesheet_file = "assets/pacman_spritesheet.png" 
        
        self.animations = {}
        self.direction = 'right'
        
        try:
            self.sheet = pygame.image.load(spritesheet_file).convert_alpha()
            
            # 1. HITUNG UKURAN PER KOTAK SECARA OTOMATIS
            sheet_w, sheet_h = self.sheet.get_size()
            
            SPRITE_WIDTH = sheet_w // 8
            SPRITE_HEIGHT = sheet_h // 4
            
            # Fungsi potong gambar
            def get_image(sheet, frame_col, frame_row, width, height):
                # Hitung koordinat x, y berdasarkan kolom dan baris
                x = frame_col * width
                y = frame_row * height
                
                image = pygame.Surface((width, height), pygame.SRCALPHA).convert_alpha()
                image.blit(sheet, (0, 0), (x, y, width, height))
                image = pygame.transform.scale(image, (TILE_SIZE, TILE_SIZE))
                return image

            frames_indices = [2, 1, 0, 1] 

            self.animations['right'] = [get_image(self.sheet, i, 0, SPRITE_WIDTH, SPRITE_HEIGHT) for i in frames_indices]
            self.animations['down']  = [get_image(self.sheet, i, 1, SPRITE_WIDTH, SPRITE_HEIGHT) for i in frames_indices]
            self.animations['left']  = [get_image(self.sheet, i, 2, SPRITE_WIDTH, SPRITE_HEIGHT) for i in frames_indices]
            self.animations['up']    = [get_image(self.sheet, i, 3, SPRITE_WIDTH, SPRITE_HEIGHT) for i in frames_indices]
            
            self.sprites_loaded = True

        except Exception as e:
            print(f"ERROR LOAD GAMBAR: {e}")
            self.sprites_loaded = False

        self.frame_index = 0
        self.animation_speed = 100 
        self.last_update = pygame.time.get_ticks()
        self.is_moving = False

        # Timer gerakan grid
        self.move_timer = 0
        self.move_delay = 150

    def update(self):
        current_time = pygame.time.get_ticks()
        keys = pygame.key.get_pressed()
        dx, dy = 0, 0
        self.is_moving = False

        # Cek Input dan tentukan Arah
        if keys[pygame.K_w]:
            dy = -1
            self.direction = 'up'
            self.is_moving = True
        elif keys[pygame.K_s]:
            dy = 1
            self.direction = 'down'
            self.is_moving = True
        elif keys[pygame.K_a]:
            dx = -1
            self.direction = 'left'
            self.is_moving = True
        elif keys[pygame.K_d]:
            dx = 1
            self.direction = 'right'
            self.is_moving = True

        # --- LOGIKA ANIMASI ---
        if self.sprites_loaded and self.is_moving:
            # Cek apakah sudah waktunya ganti frame?
            if current_time - self.last_update > self.animation_speed:
                self.last_update = current_time
                # Pindah ke frame berikutnya dalam list
                self.frame_index += 1
                # Jika sudah sampai akhir list, kembali ke 0 (looping)
                if self.frame_index >= len(self.animations[self.direction]):
                    self.frame_index = 0
        elif not self.is_moving:
            # Jika diam, tampilkan frame mulut tertutup (biasanya index 0)
             self.frame_index = 0

        if current_time - self.move_timer < self.move_delay:
            return

        if dx != 0 or dy != 0:
            next_grid_x = self.grid_x + dx
            next_grid_y = self.grid_y + dy

            if not self.game.grid.is_wall(next_grid_x, next_grid_y):
                self.grid_x = next_grid_x
                self.grid_y = next_grid_y
                self.x = (self.grid_x * TILE_SIZE) + (TILE_SIZE // 2)
                self.y = (self.grid_y * TILE_SIZE) + (TILE_SIZE // 2)
                self.move_timer = current_time

    def draw(self, screen):
        if self.sprites_loaded:
            # Ambil gambar yang sesuai berdasarkan arah dan index frame saat ini
            current_image = self.animations[self.direction][self.frame_index]
            # Gambar di tengah posisi x, y
            rect = current_image.get_rect(center=(int(self.x), int(self.y)))
            screen.blit(current_image, rect)
        else:
            # Fallback gambar lingkaran kuning jika spritesheet gagal load
            pygame.draw.circle(screen, YELLOW, (int(self.x), int(self.y)), self.radius)