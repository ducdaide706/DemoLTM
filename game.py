import random

WIDTH = 800
HEIGHT = 600

PADDLE_HEIGHT = 100
PADDLE_SPEED = 5
BALL_SIZE = 20
BALL_SPEED = 4
GAME_TIME = 90   # giây


class PongAPI:
    def __init__(self):
        # Paddle positions
        self.left_y = HEIGHT // 2
        self.right_y = HEIGHT // 2

        # Ball
        self.ball_x = WIDTH // 2
        self.ball_y = HEIGHT // 2
        self.ball_dx = random.choice([-BALL_SPEED, BALL_SPEED])
        self.ball_dy = random.choice([-BALL_SPEED, BALL_SPEED])

        # Scores
        self.score_left = 0
        self.score_right = 0

        # Game state
        self.paused = False
        self.game_over = False
        self.time_left = GAME_TIME

    # ----------------------------
    # API 1: update game state
    # ----------------------------
    def update(self, dt: float):
        if self.paused or self.game_over:
            return

        # Time countdown
        self.time_left -= dt
        if self.time_left <= 0:
            self.time_left = 0
            self.game_over = True
            self.paused = True
            return

        # Move ball
        self.ball_x += self.ball_dx
        self.ball_y += self.ball_dy

        # Bounce top/bottom
        if self.ball_y < BALL_SIZE / 2 or self.ball_y > HEIGHT - BALL_SIZE / 2:
            self.ball_dy *= -1

        # Bounce left paddle
        if (
            40 <= self.ball_x - BALL_SIZE / 2 <= 60
            and self.left_y - PADDLE_HEIGHT / 2 <= self.ball_y <= self.left_y + PADDLE_HEIGHT / 2
        ):
            self.ball_dx = abs(self.ball_dx)

        # Bounce right paddle
        if (
            WIDTH - 60 <= self.ball_x + BALL_SIZE / 2 <= WIDTH - 40
            and self.right_y - PADDLE_HEIGHT / 2 <= self.ball_y <= self.right_y + PADDLE_HEIGHT / 2
        ):
            self.ball_dx = -abs(self.ball_dx)

        # Score check
        if self.ball_x < 0:
            self.score_right += 1
            self.reset_ball(direction=1)
        elif self.ball_x > WIDTH:
            self.score_left += 1
            self.reset_ball(direction=-1)

    # ----------------------------
    # API 2: handle input
    # ----------------------------
    def apply_input(self, player: str, action: str):
        """
        player: "left" or "right"
        action: "up", "down", "pause", "reset"
        """
        if action == "pause" and not self.game_over:
            self.paused = not self.paused
        elif action == "reset":
            self.__init__()  # reset toàn bộ
        else:
            if player == "left":
                if action == "up" and self.left_y < HEIGHT - PADDLE_HEIGHT / 2:
                    self.left_y += PADDLE_SPEED
                elif action == "down" and self.left_y > PADDLE_HEIGHT / 2:
                    self.left_y -= PADDLE_SPEED
            elif player == "right":
                if action == "up" and self.right_y < HEIGHT - PADDLE_HEIGHT / 2:
                    self.right_y += PADDLE_SPEED
                elif action == "down" and self.right_y > PADDLE_HEIGHT / 2:
                    self.right_y -= PADDLE_SPEED

    # ----------------------------
    # API 3: get current state
    # ----------------------------
    def get_state(self) -> dict:
        return {
            "ball": [self.ball_x, self.ball_y],
            "paddles": {
                "left": self.left_y,
                "right": self.right_y,
            },
            "scores": {
                "left": self.score_left,
                "right": self.score_right,
            },
            "paused": self.paused,
            "game_over": self.game_over,
            "time_left": int(self.time_left),
        }

    # ----------------------------
    # Helper: reset ball
    # ----------------------------
    def reset_ball(self, direction: int):
        self.ball_x = WIDTH // 2
        self.ball_y = HEIGHT // 2
        self.ball_dx = BALL_SPEED * direction
        self.ball_dy = random.choice([-BALL_SPEED, BALL_SPEED])
