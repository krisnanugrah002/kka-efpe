# main.py
import pygame
import sys
import json
import os
from settings import *
from entities.pacman import Pacman
from entities.grid import Grid
from entities.ghost import Ghost
from search.bfs import bfs_find_path
from search.a_star import a_star_search 

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        
        # --- PERUBAHAN FONT (LOAD DARI ASSETS) ---
        # VT323 agak kecil, jadi ukurannya saya naikkan sedikit biar enak dibaca
        # Format: pygame.font.Font("path/file.ttf", ukuran)
        self.font = pygame.font.Font("assets/VT323-Regular.ttf", 40) 
        self.small_font = pygame.font.Font("assets/VT323-Regular.ttf", 25) 
        
        try:
            # Load gambar bg.png
            self.bg_img = pygame.image.load("assets/bg.png").convert()
            # Ubah ukurannya supaya pas seukuran layar (WIDTH x HEIGHT)
            self.bg_img = pygame.transform.scale(self.bg_img, (WIDTH, HEIGHT))
        except FileNotFoundError:
            print("WARNING: File assets/bg.png tidak ditemukan. Background akan hitam.")
            self.bg_img = None

       

        
        # --- STATE MANAGEMENT ---
        self.state = 'MENU' 
        
        # --- GAME DATA ---
        self.selected_map = None      
        self.selected_difficulty = None 
        
        # --- SCORING & DATA ---
        self.start_time = 0
        self.current_score = 0
        self.final_time_str = ""
        self.leaderboard_file = "leaderboard.json"
        
        self.grid = None 
        self.hint_path = [] 
        
        # --- CHEAT SYSTEM ---
        self.cheat_text = ""
        self.teleport_queue = []
        self.teleport_timer = 0 

    def draw_background(self):
        # 1. Gambar Background Image
        if self.bg_img:
            self.screen.blit(self.bg_img, (0, 0))
        else:
            self.screen.fill(BLACK)
            
        # 2. Kasih lapisan hitam transparan (Dimmer) 
        # Supaya teks Menu tetap jelas walau backgroundnya ramai
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(150) # Kegelapan (0-255), makin besar makin gelap
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))

    def load_leaderboard(self):
        if not os.path.exists(self.leaderboard_file): return []
        try:
            with open(self.leaderboard_file, 'r') as f:
                data = json.load(f)
                data.sort(key=lambda x: x['score'], reverse=True)
                return data
        except: return []

    def save_high_score(self):
        data = self.load_leaderboard()
        new_entry = {
            "difficulty": self.selected_difficulty,
            "map": self.selected_map,
            "time": self.final_time_str,
            "score": int(self.current_score)
        }
        data.append(new_entry)
        with open(self.leaderboard_file, 'w') as f:
            json.dump(data, f, indent=4)

    # --- HELPER UI (UPDATED FONT) ---
    def draw_text(self, text, size, x, y, color=TEXT_COLOR, font_obj=None, align="center"):
        # Jika font_obj tidak dikasih, kita buat font baru dari VT323 sesuai ukuran 'size'
        if font_obj:
            font = font_obj
        else:
            # DULU: font = pygame.font.SysFont(FONT_NAME, size) <-- Hapus ini
            # SEKARANG: Load dari assets
            font = pygame.font.Font("assets/VT323-Regular.ttf", size)
        
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect()
        
        if align == "center": text_rect.center = (x, y)
        elif align == "left": text_rect.midleft = (x, y)
        elif align == "right": text_rect.midright = (x, y)
        self.screen.blit(text_surface, text_rect)

    def draw_button(self, text, x, y, w, h, action=None):
        mouse = pygame.mouse.get_pos()
        click = pygame.mouse.get_pressed()
        rect = pygame.Rect(x, y, w, h)
        if rect.collidepoint(mouse):
            pygame.draw.rect(self.screen, BUTTON_HOVER_COLOR, rect)
            if click[0] == 1 and action is not None:
                pygame.time.delay(200) 
                return True
        else:
            pygame.draw.rect(self.screen, BUTTON_COLOR, rect)
        
        # Pakai self.font (Ukuran 40) biar konsisten
        self.draw_text(text, 35, x + w/2, y + h/2, font_obj=None) 
        return False

    # --- LAYAR MENU & LAINNYA ---
    def show_start_screen(self):
        self.draw_background()
     
        # Judul Besar (Size 80)
        self.draw_text("PACMAN SEARCH", 100, WIDTH/2, HEIGHT/4, YELLOW)
        
        if self.draw_button("START GAME", WIDTH/2 - 100, HEIGHT/2, 200, 50, "start"): self.state = 'MAP_SELECT'
        if self.draw_button("LEADERBOARD", WIDTH/2 - 100, HEIGHT/2 + 70, 200, 50, "leaderboard"): self.state = 'LEADERBOARD'
        if self.draw_button("QUIT", WIDTH/2 - 100, HEIGHT/2 + 140, 200, 50, "quit"):
            self.running = False; pygame.quit(); sys.exit()

    def show_leaderboard_screen(self):
        self.draw_background()
        
        self.draw_text("TOP SCORES", 60, WIDTH/2, 50, YELLOW)
        
        # Header (Geser naik dikit ke Y=90 biar muat banyak)
        header_y = 90  
        pygame.draw.line(self.screen, WHITE, (50, header_y + 30), (WIDTH-50, header_y + 30), 2)
        
        # Header Tabel
        self.draw_text("RANK", 30, 80, header_y, GREY)
        self.draw_text("SCORE", 30, 200, header_y, GREY)
        self.draw_text("DIFF", 30, 350, header_y, GREY)
        self.draw_text("MAP", 30, 500, header_y, GREY)
        self.draw_text("TIME", 30, 650, header_y, GREY)
        
        data = self.load_leaderboard()
        
        # Start Y (Posisi baris pertama)
        start_y = 140 
        
        # --- UBAH DISINI (TOP 10) ---
        # Ganti data[:8] menjadi data[:10]
        for i, entry in enumerate(data[:10]): 
            
            # Jarak antar baris (gap) saya kecilkan sedikit dari 40 ke 35 
            # supaya 10 baris muat dengan rapi dan tidak nabrak tombol Back
            y = start_y + (i * 35) 
            
            color = WHITE
            if i == 0: color = YELLOW
            elif i == 1: color = (192, 192, 192)
            elif i == 2: color = (205, 127, 50)
            
            # Isi Tabel
            self.draw_text(f"#{i+1}", 30, 80, y, color)
            self.draw_text(str(int(entry['score'])), 30, 200, y, color)
            self.draw_text(entry['difficulty'], 30, 350, y, color)
            self.draw_text(f"Map {entry['map']}", 30, 500, y, color)
            self.draw_text(str(entry['time']), 30, 650, y, color)
            
        if not data: self.draw_text("No records yet.", 40, WIDTH/2, HEIGHT/2, GREY)
        
        # Tombol Back tetap di bawah
        if self.draw_button("BACK", 50, HEIGHT - 80, 100, 50, "back"): self.state = 'MENU'

    def show_map_selection(self):
        self.draw_background()
        self.draw_text("SELECT MAP", 60, WIDTH/2, HEIGHT/4, WHITE)
        if self.draw_button("MAP A", WIDTH/2 - 100, 250, 200, 50, "map_a"): self.selected_map = 'A'; self.state = 'DIFF_SELECT'
        if self.draw_button("MAP B", WIDTH/2 - 100, 320, 200, 50, "map_b"): self.selected_map = 'B'; self.state = 'DIFF_SELECT'
        if self.draw_button("MAP C", WIDTH/2 - 100, 390, 200, 50, "map_c"): self.selected_map = 'C'; self.state = 'DIFF_SELECT'
        if self.draw_button("BACK", 50, HEIGHT - 80, 100, 50, "back"): self.state = 'MENU'

    def show_difficulty_selection(self):
        self.draw_background()
        self.draw_text(f"MAP {self.selected_map} SELECTED", 30, WIDTH/2, 100, GREY)
        self.draw_text("SELECT DIFFICULTY", 60, WIDTH/2, 150, WHITE)
        if self.draw_button("EASY", WIDTH/2 - 100, 250, 200, 50, "easy"): self.selected_difficulty = 'Easy'; self.start_game()
        if self.draw_button("NORMAL", WIDTH/2 - 100, 320, 200, 50, "normal"): self.selected_difficulty = 'Normal'; self.start_game()
        if self.draw_button("HARD", WIDTH/2 - 100, 390, 200, 50, "hard"): self.selected_difficulty = 'Hard'; self.start_game()
        if self.draw_button("BACK", 50, HEIGHT - 80, 100, 50, "back"): self.state = 'MAP_SELECT'
    
    def show_pause_screen(self):
        # 1. Bikin efek layar gelap transparan (Dimmer)
        # Biar pemain masih bisa intip map di belakangnya dikit
        s = pygame.Surface((WIDTH, HEIGHT))
        s.set_alpha(150) # Transparan
        s.fill(BLACK)
        self.screen.blit(s, (0,0))
        
        # 2. Kotak Menu (Background Menu)
        # Ukuran kotak: 300x350, ditaruh di tengah
        menu_w, menu_h = 400, 400
        menu_x, menu_y = (WIDTH - menu_w)//2, (HEIGHT - menu_h)//2
        
        # Gambar kotaknya (Warna Biru Tua biar beda dikit)
        pygame.draw.rect(self.screen, (0, 0, 50), (menu_x, menu_y, menu_w, menu_h))
        # Garis pinggir putih
        pygame.draw.rect(self.screen, WHITE, (menu_x, menu_y, menu_w, menu_h), 3)
        
        # 3. Judul "PAUSED"
        self.draw_text("PAUSED", 60, WIDTH/2, menu_y + 50, YELLOW)
        
        # 4. Tombol-tombol
        # Resume
        if self.draw_button("RESUME", WIDTH/2 - 100, menu_y + 120, 200, 50, "resume"):
            self.state = 'PLAYING' # Balik main
            
        # Restart (Ulang Level yang sama)
        if self.draw_button("RESTART", WIDTH/2 - 100, menu_y + 180, 200, 50, "restart"):
            self.start_game() # Reset game
            
        # Main Menu
        if self.draw_button("MAIN MENU", WIDTH/2 - 100, menu_y + 240, 200, 50, "menu"):
            self.state = 'MENU' # Balik ke menu awal
            
        # Quit Game
        if self.draw_button("QUIT GAME", WIDTH/2 - 100, menu_y + 300, 200, 50, "quit"):
            self.running = False; pygame.quit(); sys.exit()

    def show_game_over_screen(self):
        s = pygame.Surface((WIDTH, HEIGHT)); s.set_alpha(10); s.fill(BLACK); self.screen.blit(s, (0,0))
        self.draw_text("GAME OVER!", 100, WIDTH/2, HEIGHT/3, RED)
        self.draw_text(f"Score: {int(self.current_score)}", 50, WIDTH/2, HEIGHT/2, WHITE)
        if self.draw_button("TRY AGAIN", WIDTH/2 - 100, HEIGHT/2 + 60, 200, 50, "retry"): self.state = 'DIFF_SELECT'
        if self.draw_button("MENU", WIDTH/2 - 100, HEIGHT/2 + 130, 200, 50, "menu"): self.state = 'MENU'

    def show_win_screen(self):
        self.draw_background()
        self.draw_text("YOU WIN!", 100, WIDTH/2, HEIGHT/3, GREEN)
        self.draw_text(f"Final Score: {int(self.current_score)}", 60, WIDTH/2, HEIGHT/2 - 20, YELLOW)
        self.draw_text(f"Time: {self.final_time_str}", 40, WIDTH/2, HEIGHT/2 + 30, WHITE)
        if self.draw_button("PLAY AGAIN", WIDTH/2 - 100, HEIGHT/2 + 100, 200, 50, "retry"): self.state = 'DIFF_SELECT'
        if self.draw_button("MENU", WIDTH/2 - 100, HEIGHT/2 + 170, 200, 50, "menu"): self.state = 'MENU'

    def start_game(self):
        self.grid = Grid(self.selected_map) 
        self.hint_path = []
        self.teleport_queue = [] 
        
        start_x, start_y = self.grid.find_player_start()
        self.pacman = Pacman(self, start_x, start_y)
        
        ghost_count = 10
        if self.selected_difficulty == 'Normal': ghost_count = 12
        elif self.selected_difficulty == 'Hard': ghost_count = 15
            
        self.ghosts = [] 
        ghost_start_x, ghost_start_y = self.grid.find_ghost_start()
        for i in range(ghost_count):
            self.ghosts.append(Ghost(self, ghost_start_x, ghost_start_y, i))
        
        self.start_time = pygame.time.get_ticks()
        self.state = 'PLAYING'

    def execute_teleport_cheat(self):
        print("CHEAT ACTIVATED: C28 TELEPORT!")
        coins = []
        for y, row in enumerate(self.grid.map_data):
            for x, tile in enumerate(row):
                if tile == COIN:
                    coins.append((x, y))
        
        current_pos = (self.pacman.grid_x, self.pacman.grid_y)
        sorted_coins = []
        while coins:
            nearest_coin = None
            min_dist = float('inf')
            for c in coins:
                path = a_star_search(self.grid, current_pos, c)
                if path:
                    dist = len(path)
                    if dist < min_dist:
                        min_dist = dist
                        nearest_coin = c
            if nearest_coin:
                sorted_coins.append(nearest_coin)
                coins.remove(nearest_coin)
                current_pos = nearest_coin
            else: break
        self.teleport_queue = sorted_coins

    def run(self):
        while self.running:
            self.clock.tick(FPS)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                
                # --- LOGIKA TOMBOL KEYBOARD ---
                if event.type == pygame.KEYDOWN:
                    
                    # 1. Kalau lagi main, tekan ESC buat PAUSE
                    if self.state == 'PLAYING':
                        if event.key == pygame.K_ESCAPE:
                            self.state = 'PAUSED'
                        # (Tombol lain kayak P dan Q tetep jalan pas PLAYING)
                        elif event.key == pygame.K_p: 
                            self.state = 'CHEAT_INPUT'; self.cheat_text = ""
                            
                    # 2. Kalau lagi PAUSE, tekan ESC buat RESUME
                    elif self.state == 'PAUSED':
                        if event.key == pygame.K_ESCAPE:
                            self.state = 'PLAYING'
                            
                    # 3. Kalau lagi masukin CHEAT, tekan ESC buat batal
                    elif self.state == 'CHEAT_INPUT':
                        if event.key == pygame.K_ESCAPE: self.state = 'PLAYING'
                        elif event.key == pygame.K_RETURN: 
                            if self.cheat_text.upper() == "C28": self.execute_teleport_cheat()
                            self.state = 'PLAYING'
                        elif event.key == pygame.K_BACKSPACE: self.cheat_text = self.cheat_text[:-1]
                        else: 
                            if len(self.cheat_text) < 10: self.cheat_text += event.unicode

            # --- BAGIAN TAMPILAN (UPDATE DRAW) ---
            # Tambahkan 'PAUSED' ke dalam list pengecekan state
            if self.state in ['MENU', 'LEADERBOARD', 'MAP_SELECT', 'DIFF_SELECT', 'GAMEOVER', 'WIN', 'PAUSED']:
                if self.state == 'MENU': self.show_start_screen()
                elif self.state == 'LEADERBOARD': self.show_leaderboard_screen()
                elif self.state == 'MAP_SELECT': self.show_map_selection()
                elif self.state == 'DIFF_SELECT': self.show_difficulty_selection()
                elif self.state == 'GAMEOVER': self.show_game_over_screen()
                elif self.state == 'WIN': self.show_win_screen()
                
                # === TAMBAHKAN INI ===
                elif self.state == 'PAUSED': 
                    # Gambar dulu map-nya di belakang (biar transparan)
                    if self.bg_img: self.screen.blit(self.bg_img, (0,0))
                    if self.grid: self.grid.draw(self.screen)
                    # Baru timpa dengan layar pause
                    self.show_pause_screen()
            elif self.state == 'PLAYING' or self.state == 'CHEAT_INPUT':
                if self.bg_img:
                    # Gambar background di posisi (0,0)
                    self.screen.blit(self.bg_img, (0,0))
                else:
                    # Jaga-jaga kalau gambar gak ketemu, pakai hitam
                    self.screen.fill(BLACK)
                elapsed_ms = pygame.time.get_ticks() - self.start_time
                elapsed_sec = elapsed_ms // 1000
                mins, secs = elapsed_sec // 60, elapsed_sec % 60
                time_str = f"{mins:02}:{secs:02}"
                self.current_score = max(0, 10000 - (elapsed_sec * 10))

                if self.teleport_queue:
                    current_time = pygame.time.get_ticks()
                    if current_time - self.teleport_timer > 5000:   #teleport every 5 seconds
                        self.teleport_timer = current_time
                        tx, ty = self.teleport_queue.pop(0)
                        self.pacman.grid_x, self.pacman.grid_y = tx, ty
                        self.pacman.x = (tx * TILE_SIZE) + (TILE_SIZE // 2)
                        self.pacman.y = (ty * TILE_SIZE) + (TILE_SIZE // 2)
                        self.grid.eat_coin(tx, ty)

                if self.grid:
                    self.grid.draw(self.screen)
                    if not self.teleport_queue:
                        keys = pygame.key.get_pressed()
                        if keys[pygame.K_q]:
                            self.hint_path = bfs_find_path(self.grid, self.pacman.grid_x, self.pacman.grid_y)
                        else: self.hint_path = []  
                        if self.hint_path: self.grid.draw_path(self.screen, self.hint_path)

                player_rect = pygame.Rect(self.pacman.x - 10, self.pacman.y - 10, 20, 20)
                for ghost in self.ghosts:
                    ghost.update()
                    ghost.draw(self.screen)
                    if player_rect.colliderect(pygame.Rect(ghost.x-10, ghost.y-10, 20, 20)) and not self.teleport_queue:
                        self.state = 'GAMEOVER'

                if hasattr(self, 'pacman'):
                    if not self.teleport_queue: self.pacman.update()
                    self.pacman.draw(self.screen)
                    if not self.teleport_queue and self.grid.eat_coin(self.pacman.grid_x, self.pacman.grid_y): pass

                    if self.grid.get_coin_count() == 0:
                        self.final_time_str = time_str
                        self.save_high_score()
                        self.state = 'WIN'

                self.draw_text(f"TIME: {time_str}", 30, 80, 30, WHITE)
                self.draw_text(f"SCORE: {int(self.current_score)}", 40, WIDTH - 100, 30, WHITE)
                self.draw_text(f"Coins: {self.grid.get_coin_count()}", 40, WIDTH/2, 30, YELLOW)
                
                if self.teleport_queue:
                    self.draw_text("CHEAT: A* TELEPORT ACTIVE...", 30, WIDTH/2, HEIGHT - 20, RED)
                else:
                    self.draw_text("[Q] HINT  |  [P] CHEAT", 30, WIDTH/2, HEIGHT - 20, GREEN)

                if self.state == 'CHEAT_INPUT':
                    box_rect = pygame.Rect(WIDTH//2 - 150, HEIGHT//2 - 50, 300, 100)
                    pygame.draw.rect(self.screen, BLUE, box_rect)
                    pygame.draw.rect(self.screen, WHITE, box_rect, 2)
                    self.draw_text("ENTER CHEAT CODE:", 30, WIDTH//2, HEIGHT//2 - 20, WHITE)
                    input_bg = pygame.Rect(WIDTH//2 - 100, HEIGHT//2 + 5, 200, 30)
                    pygame.draw.rect(self.screen, WHITE, input_bg)
                    self.draw_text(self.cheat_text, 35, WIDTH//2, HEIGHT//2 + 20, BLACK)

            pygame.display.flip() 

        pygame.quit()
        sys.exit()

if __name__ == '__main__':
    game = Game()
    game.run()