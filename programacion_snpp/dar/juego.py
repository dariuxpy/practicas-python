import arcade
import random

# Tamaño de pantalla
WIDTH = 600
HEIGHT = 400
TITLE = "Esquiva los enemigos"

# Clase principal del juego
class Juego(arcade.Window):

    def __init__(self):
        super().__init__(WIDTH, HEIGHT, TITLE)

        self.player_x = WIDTH // 2
        self.player_y = 50

        self.enemy_x = random.randint(20, WIDTH - 20)
        self.enemy_y = HEIGHT

        self.score = 0

    def on_draw(self):
        arcade.start_render()

        # jugador
        arcade.draw_rectangle_filled(self.player_x, self.player_y, 40, 40, arcade.color.BLUE)

        # enemigo
        arcade.draw_rectangle_filled(self.enemy_x, self.enemy_y, 40, 40, arcade.color.RED)

        arcade.draw_text(f"Puntos: {self.score}", 10, 10, arcade.color.BLACK, 16)

    def on_update(self, delta_time):

        self.enemy_y -= 4

        if self.enemy_y < 0:
            self.enemy_y = HEIGHT
            self.enemy_x = random.randint(20, WIDTH - 20)
            self.score += 1

        # colisión
        if abs(self.player_x - self.enemy_x) < 40 and abs(self.player_y - self.enemy_y) < 40:
            print("Game Over! Puntos:", self.score)
            arcade.close_window()

    def on_key_press(self, key, modifiers):

        if key == arcade.key.LEFT:
            self.player_x -= 20

        if key == arcade.key.RIGHT:
            self.player_x += 20


game = Juego()
arcade.run()