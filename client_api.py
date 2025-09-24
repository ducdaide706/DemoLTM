import arcade
from game_api import PongAPI, BALL_SIZE, PADDLE_HEIGHT, HEIGHT, WIDTH, BALL_SPEED, PADDLE_SPEED

# Kích thước cửa sổ
WIDTH = 800
HEIGHT = 600

# Paddle
PADDLE_WIDTH = 20
PADDLE_HEIGHT = 100

# Bóng
BALL_SIZE = 20

# Màu
WHITE = arcade.color.WHITE
YELLOW = arcade.color.YELLOW
LIGHT = arcade.color.LIGHT_GRAY


class PongClient(arcade.Window):
    def __init__(self):
        super().__init__(WIDTH, HEIGHT, "Pong Client (Arcade + PongAPI)")
        self.api = PongAPI()   # Game logic API
        self.keys = set()      # Trạng thái bàn phím

    def on_draw(self):
        self.clear()
        state = self.api.get_state()

        # Paddle trái
        arcade.draw_lrbt_rectangle_filled(
            50 - PADDLE_WIDTH / 2,
            50 + PADDLE_WIDTH / 2,
            state["paddles"]["left"] - PADDLE_HEIGHT / 2,
            state["paddles"]["left"] + PADDLE_HEIGHT / 2,
            WHITE,
        )

        # Paddle phải
        arcade.draw_lrbt_rectangle_filled(
            WIDTH - 50 - PADDLE_WIDTH / 2,
            WIDTH - 50 + PADDLE_WIDTH / 2,
            state["paddles"]["right"] - PADDLE_HEIGHT / 2,
            state["paddles"]["right"] + PADDLE_HEIGHT / 2,
            WHITE,
        )

        # Bóng
        arcade.draw_circle_filled(state["ball"][0], state["ball"][1], BALL_SIZE / 2, YELLOW)

        # Điểm số
        arcade.draw_text(str(state["scores"]["left"]), WIDTH // 4, HEIGHT - 50, WHITE, 36, anchor_x="center")
        arcade.draw_text(str(state["scores"]["right"]), 3 * WIDTH // 4, HEIGHT - 50, WHITE, 36, anchor_x="center")

        # Timer
        arcade.draw_text(f"Time: {state['time_left']}s", WIDTH // 2, HEIGHT - 50, WHITE, 20, anchor_x="center")

        # Hướng dẫn
        arcade.draw_text(
            "W/S: Left paddle    Up/Down: Right paddle    SPACE: Pause/Resume    R: Reset scores",
            WIDTH / 2,
            20,
            LIGHT,
            14,
            anchor_x="center",
        )

        # Hiển thị kết quả khi game over
        if state["game_over"]:
            if state["scores"]["left"] > state["scores"]["right"]:
                result = "Left Won!"
            elif state["scores"]["right"] > state["scores"]["left"]:
                result = "Right Won!"
            else:
                result = "Draw!"
            arcade.draw_text(result, WIDTH / 2, HEIGHT / 2, WHITE, 40, anchor_x="center")

    def on_update(self, delta_time: float):
        # Cập nhật game qua API
        self.api.update(delta_time)

    def on_key_press(self, key, modifiers):
        self.keys.add(key)
        if key == arcade.key.SPACE:
            self.api.apply_input("left", "pause")
        elif key == arcade.key.R:
            self.api.apply_input("left", "reset")

    def on_key_release(self, key, modifiers):
        self.keys.discard(key)

    def on_update(self, delta_time: float):
        # Map input sang API
        if arcade.key.W in self.keys:
            self.api.apply_input("left", "up")
        if arcade.key.S in self.keys:
            self.api.apply_input("left", "down")
        if arcade.key.UP in self.keys:
            self.api.apply_input("right", "up")
        if arcade.key.DOWN in self.keys:
            self.api.apply_input("right", "down")

        # Gọi update game logic
        self.api.update(delta_time)


if __name__ == "__main__":
    game = PongClient()
    arcade.run()
