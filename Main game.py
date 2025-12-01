"""
Snake Game - A classic snake game implementation using Pygame

This game allows the player to control a snake that grows longer as it eats food.
The game ends when the snake collides with itself.
"""

import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Game Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Color Constants
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 200, 0)
RED = (255, 0, 0)
GRAY = (50, 50, 50)

# Game Settings
FPS = 10
FONT_SIZE = 36


class Snake:
    """
    Represents the snake in the game.

    The snake moves in a grid-based system and grows when it eats food.
    """

    def __init__(self):
        """Initialize the snake at the center of the screen."""
        self.length = 1
        self.positions = [(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]
        self.direction = random.choice([(0, -1), (0, 1), (-1, 0), (1, 0)])
        self.color = GREEN
        self.score = 0

    def get_head_position(self):
        """Return the position of the snake's head."""
        return self.positions[0]

    def turn(self, direction):
        """
        Change the snake's direction.

        Prevents the snake from turning 180 degrees (into itself).

        Args:
            direction: A tuple (x, y) representing the new direction
        """
        if self.length > 1 and (direction[0] * -1, direction[1] * -1) == self.direction:
            return
        self.direction = direction

    def move(self):
        """
        Move the snake one step in its current direction.

        The snake wraps around the screen edges. Returns False if the
        snake collides with itself, True otherwise.
        """
        current_head = self.get_head_position()
        x, y = self.direction

        # Calculate new head position with screen wrapping
        new_head = (
            (current_head[0] + (x * GRID_SIZE)) % SCREEN_WIDTH,
            (current_head[1] + (y * GRID_SIZE)) % SCREEN_HEIGHT
        )

        # Check for self-collision (skip first 2 segments)
        if len(self.positions) > 2 and new_head in self.positions[2:]:
            return False

        # Add new head position
        self.positions.insert(0, new_head)

        # Remove tail if snake hasn't grown
        if len(self.positions) > self.length:
            self.positions.pop()

        return True

    def grow(self):
        """Increase the snake's length and score."""
        self.length += 1
        self.score += 10

    def reset(self):
        """Reset the snake to its initial state."""
        self.length = 1
        self.positions = [(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]
        self.direction = random.choice([(0, -1), (0, 1), (-1, 0), (1, 0)])
        self.score = 0

    def draw(self, surface):
        """
        Draw the snake on the given surface.

        Args:
            surface: Pygame surface to draw on
        """
        for i, position in enumerate(self.positions):
            rect = pygame.Rect(position[0], position[1], GRID_SIZE, GRID_SIZE)
            # Draw head slightly darker
            color = DARK_GREEN if i == 0 else self.color
            pygame.draw.rect(surface, color, rect)
            pygame.draw.rect(surface, WHITE, rect, 1)


class Food:
    """
    Represents food in the game.

    Food appears at random positions and causes the snake to grow when eaten.
    """

    def __init__(self):
        """Initialize food at a random position."""
        self.position = (0, 0)
        self.color = RED
        self.randomize_position()

    def randomize_position(self, snake_positions=None):
        """
        Place food at a random position on the grid.

        Args:
            snake_positions: List of positions occupied by the snake (optional)
        """
        while True:
            self.position = (
                random.randint(0, GRID_WIDTH - 1) * GRID_SIZE,
                random.randint(0, GRID_HEIGHT - 1) * GRID_SIZE
            )
            # Ensure food doesn't spawn on the snake
            if snake_positions is None or self.position not in snake_positions:
                break

    def draw(self, surface):
        """
        Draw the food on the given surface.

        Args:
            surface: Pygame surface to draw on
        """
        rect = pygame.Rect(self.position[0], self.position[1], GRID_SIZE, GRID_SIZE)
        pygame.draw.rect(surface, self.color, rect)
        pygame.draw.rect(surface, WHITE, rect, 1)


class Game:
    """
    Main game controller that manages game state and rendering.
    """

    def __init__(self):
        """Initialize the game."""
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, FONT_SIZE)
        self.snake = Snake()
        self.food = Food()
        self.running = True
        self.game_over = False

    def handle_events(self):
        """Process user input events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    self.running = False
                elif event.key == pygame.K_r and self.game_over:
                    # Restart game
                    self.snake.reset()
                    self.food.randomize_position(self.snake.positions)
                    self.game_over = False
                elif not self.game_over:
                    # Handle snake movement
                    if event.key == pygame.K_UP:
                        self.snake.turn((0, -1))
                    elif event.key == pygame.K_DOWN:
                        self.snake.turn((0, 1))
                    elif event.key == pygame.K_LEFT:
                        self.snake.turn((-1, 0))
                    elif event.key == pygame.K_RIGHT:
                        self.snake.turn((1, 0))

    def update(self):
        """Update game state."""
        if not self.game_over:
            # Move snake and check for collision
            if not self.snake.move():
                self.game_over = True

            # Check if snake ate the food
            if self.snake.get_head_position() == self.food.position:
                self.snake.grow()
                self.food.randomize_position(self.snake.positions)

    def draw_grid(self):
        """Draw the game grid."""
        for y in range(0, SCREEN_HEIGHT, GRID_SIZE):
            for x in range(0, SCREEN_WIDTH, GRID_SIZE):
                rect = pygame.Rect(x, y, GRID_SIZE, GRID_SIZE)
                pygame.draw.rect(self.screen, GRAY, rect, 1)

    def draw_score(self):
        """Draw the current score on the screen."""
        score_text = self.font.render(f"Score: {self.snake.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))

    def draw_game_over(self):
        """Draw the game over screen."""
        # Semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))

        # Game over text
        game_over_text = self.font.render("GAME OVER!", True, RED)
        score_text = self.font.render(f"Final Score: {self.snake.score}", True, WHITE)
        restart_text = self.font.render("Press R to Restart or Q to Quit", True, WHITE)

        # Center the text
        self.screen.blit(game_over_text,
                        (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2,
                         SCREEN_HEIGHT // 2 - 60))
        self.screen.blit(score_text,
                        (SCREEN_WIDTH // 2 - score_text.get_width() // 2,
                         SCREEN_HEIGHT // 2))
        self.screen.blit(restart_text,
                        (SCREEN_WIDTH // 2 - restart_text.get_width() // 2,
                         SCREEN_HEIGHT // 2 + 60))

    def draw(self):
        """Render all game elements."""
        self.screen.fill(BLACK)
        self.draw_grid()
        self.food.draw(self.screen)
        self.snake.draw(self.screen)
        self.draw_score()

        if self.game_over:
            self.draw_game_over()

        pygame.display.update()

    def run(self):
        """Main game loop."""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()


def main():
    """Entry point for the game."""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
