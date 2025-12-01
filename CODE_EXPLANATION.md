# Snake Game - Code Explanation

## Overview
This is a classic Snake game implementation using the Pygame library. The player controls a snake that moves around the screen, eating food to grow longer. The game ends when the snake collides with itself.

---

## Code Structure

### 1. **Constants and Configuration** (Lines 15-32)

```python
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
GRID_SIZE = 20
```

These define the game window size and the grid system. The grid divides the screen into 20x20 pixel cells, making movement predictable and collision detection easier.

**Color Constants:**
- `BLACK`, `WHITE`, `GREEN`, `DARK_GREEN`, `RED`, `GRAY` - Define RGB color tuples for consistent styling

**Game Settings:**
- `FPS = 10` - Game speed (10 frames per second)
- `FONT_SIZE = 36` - Text size for score and game over screen

---

## 2. **Snake Class** (Lines 35-120)

The `Snake` class encapsulates all snake-related behavior and data.

### Key Attributes:
- `self.length`: Current length of the snake
- `self.positions`: List of (x, y) tuples representing each segment
- `self.direction`: Current movement direction as (x, y) vector
- `self.score`: Player's current score

### Key Methods:

#### `__init__(self)` (Lines 42-48)
Initializes the snake at the center of the screen with:
- Length of 1
- Random starting direction
- Score of 0

#### `get_head_position(self)` (Lines 50-52)
Returns the position of the snake's head (first element in positions list).

#### `turn(self, direction)` (Lines 54-65)
Changes the snake's direction with a critical safety check:
```python
if self.length > 1 and (direction[0] * -1, direction[1] * -1) == self.direction:
    return
```
This prevents the snake from turning 180° directly into itself, which would cause instant collision.

#### `move(self)` (Lines 67-94)
The core movement logic:

1. **Calculate new head position** with screen wrapping:
   ```python
   new_head = (
       (current_head[0] + (x * GRID_SIZE)) % SCREEN_WIDTH,
       (current_head[1] + (y * GRID_SIZE)) % SCREEN_HEIGHT
   )
   ```
   The modulo operator `%` makes the snake wrap around screen edges.

2. **Collision detection**:
   ```python
   if len(self.positions) > 2 and new_head in self.positions[2:]:
       return False
   ```
   Checks if the new head position overlaps with the snake's body (skipping the first 2 segments to avoid false positives).

3. **Update positions**:
   - Insert new head at the beginning
   - Remove tail if the snake hasn't grown

#### `grow(self)` (Lines 96-99)
Increases length by 1 and adds 10 points to the score.

#### `draw(self, surface)` (Lines 108-120)
Renders the snake:
- Head is drawn in `DARK_GREEN` for visual distinction
- Body segments are `GREEN`
- White borders around each segment for clarity

---

## 3. **Food Class** (Lines 123-161)

Represents the food that the snake eats to grow.

### Key Methods:

#### `randomize_position(self, snake_positions=None)` (Lines 136-150)
Places food at a random grid position:
```python
while True:
    self.position = (
        random.randint(0, GRID_WIDTH - 1) * GRID_SIZE,
        random.randint(0, GRID_HEIGHT - 1) * GRID_SIZE
    )
    if snake_positions is None or self.position not in snake_positions:
        break
```
The while loop ensures food never spawns on the snake's body.

---

## 4. **Game Class** (Lines 164-274)

The main game controller that coordinates all game elements.

### Key Attributes:
- `self.screen`: Pygame display surface
- `self.snake`: Snake instance
- `self.food`: Food instance
- `self.game_over`: Boolean flag for game state

### Key Methods:

#### `handle_events(self)` (Lines 180-202)
Processes all user input:
- **Q key or window close**: Quit game
- **R key**: Restart game after game over
- **Arrow keys**: Control snake direction (only when game is active)

#### `update(self)` (Lines 204-214)
Updates game state each frame:

1. **Move snake** and check for self-collision:
   ```python
   if not self.snake.move():
       self.game_over = True
   ```

2. **Check for food collision**:
   ```python
   if self.snake.get_head_position() == self.food.position:
       self.snake.grow()
       self.food.randomize_position(self.snake.positions)
   ```

#### `draw_grid(self)` (Lines 216-221)
Draws subtle gray grid lines for visual reference.

#### `draw_score(self)` (Lines 223-226)
Displays the current score in the top-left corner.

#### `draw_game_over(self)` (Lines 228-250)
Creates an overlay screen when the game ends:
- Semi-transparent black background (alpha = 128)
- "GAME OVER!" message
- Final score
- Restart instructions

#### `draw(self)` (Lines 252-263)
Renders all game elements in the correct order:
1. Fill background with black
2. Draw grid
3. Draw food
4. Draw snake
5. Draw score
6. Draw game over screen (if applicable)

#### `run(self)` (Lines 265-274)
The main game loop:
```python
while self.running:
    self.handle_events()  # Process input
    self.update()         # Update game state
    self.draw()          # Render everything
    self.clock.tick(FPS) # Maintain consistent frame rate
```

---

## Key Improvements from Original Code

### 1. **Object-Oriented Design**
- Added `Food` class for better encapsulation
- Added `Game` class to manage overall game state
- Separated concerns (rendering, logic, input handling)

### 2. **Score System**
- Snake tracks its own score
- Score increases by 10 points per food eaten
- Score displayed during gameplay and at game over

### 3. **Game Over Screen**
- Visual feedback when player loses
- Displays final score
- Ability to restart without closing the game (Press R)

### 4. **Better Code Organization**
- Clear separation of responsibilities
- Each class has a single, well-defined purpose
- Methods are small and focused

### 5. **Enhanced Documentation**
- Comprehensive docstrings for all classes and methods
- Inline comments explaining complex logic
- Clear variable and function names

### 6. **Improved Food Spawning**
- Food never spawns on the snake's body
- Uses intelligent random placement with validation

### 7. **Visual Enhancements**
- Snake head is darker than body for better visibility
- Grid lines for visual reference
- Semi-transparent game over overlay

### 8. **Code Quality**
- Consistent naming conventions
- Better variable names
- More maintainable and extensible structure

---

## How to Play

1. **Run the game**: `python "Main game.py"`
2. **Controls**:
   - Arrow keys: Move the snake
   - Q: Quit the game
   - R: Restart after game over
3. **Objective**: Eat the red food to grow longer and increase your score
4. **Game Over**: The game ends when the snake collides with itself

---

## Game Mechanics

### Movement System
- Grid-based movement (20x20 pixel cells)
- Snake moves one grid cell per frame
- Screen wrapping: exiting one side brings you to the opposite side

### Collision Detection
- **Food collision**: Exact position match with snake head
- **Self collision**: Head overlaps any body segment (except first 2)

### Growth Mechanism
- When food is eaten, `snake.length` increases
- The tail isn't removed on the next move, making the snake visibly longer
- Score increases by 10 points

### Direction Changes
- Cannot reverse directly (no 180° turns)
- Multiple direction changes in a single frame are queued naturally by Pygame events

---

## Technical Details

### Coordinate System
- Origin (0, 0) is at the top-left corner
- X increases to the right
- Y increases downward

### Direction Vectors
- Up: (0, -1)
- Down: (0, 1)
- Left: (-1, 0)
- Right: (1, 0)

### Screen Wrapping Formula
```python
new_position = (old_position + movement) % screen_dimension
```

This ensures positions always stay within bounds and wrap around edges.

---

## Potential Future Enhancements

1. **Difficulty levels** - Increase speed as score increases
2. **High score tracking** - Save best scores to a file
3. **Sound effects** - Add audio feedback
4. **Power-ups** - Special food with different effects
5. **Obstacles** - Add walls or barriers to increase difficulty
6. **Multiplayer** - Two-player mode with different colored snakes
7. **Pause functionality** - Ability to pause the game
8. **Custom themes** - Different color schemes or skins

---

## Dependencies

- **Python 3.x**
- **Pygame library**: Install with `pip install pygame`

---

## Code Quality Features

1. **Type hints**: Could be added for better IDE support
2. **Error handling**: Pygame initialization checks
3. **Constants**: All magic numbers extracted to named constants
4. **Separation of concerns**: Clear division between game logic, rendering, and input
5. **Single Responsibility Principle**: Each class has one clear purpose
6. **DRY (Don't Repeat Yourself)**: Common operations extracted to methods
