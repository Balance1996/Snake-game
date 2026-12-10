# My Snake Game

## 1. Project Overview

This project is a Python implementation of the classic Snake Game using the Turtle graphics module. The game runs on an 800 × 600 pixel screen.

The objective is to control the snake using the WASD keys, navigate around the game area, and consume food items to increase its length and score. Each time the snake consumes food, its score increases by one, and an additional segment is added to its body.

Food items are randomly relocated to unoccupied positions within the game boundaries, preventing them from spawning inside the snake's body.

The game has two collision-based failure conditions:

- **Wall collision:** The snake's head touches or crosses the designated screen boundaries.
- **Self-collision:** The snake's head overlaps with any of its body segments, including the tail.

The objective is to survive for as long as possible while accumulating the highest score.

## 2. Modules Required

| Module | Purpose |
|---|---|
| `turtle` | Provides the `Screen` and `Turtle` objects for creating the game window, drawing game elements and controlling movement. |
| `random` | Provides `randrange()` to generate random coordinates for food placement. |
| `snakeart` | Custom Python module containing ASCII artwork used for the game introduction and game-over display. |

## 3. Implementation Process and Logic

### Step 1: Screen Configuration

**Objective:** Establish the game environment and configure its initial appearance.

The `Screen()` constructor creates the game screen object, which is assigned to the variable `screen`.

The `setup()` method establishes the game window dimensions at 800 × 600 pixels. The background colour is set to black using `bgcolor()`, while `title()` assigns the window title as "My Snake Game".

Finally, the imported ASCII artwork stored in the `img` variable is displayed using `print(img)` in the Python console.

**Expected Outcome:** An 800 × 600 pixel game window with a black background and a custom title, accompanied by introductory ASCII artwork in the console.

### Step 2: Initialising the Snake Segments

**Objective:** Create the initial three-segment snake and store its Turtle objects in a list for easier management.

The player's score is initialised to 0, while `segment_parts` is assigned an empty list to store the snake's individual Turtle objects.

A `for` loop iterates three times to create three independent `Turtle()` objects. Each object is configured with a square shape, green colour, fastest animation speed and its original dimensions using `shapesize(stretch_wid=1, stretch_len=1)`.

Before being appended to `segment_parts`, each Turtle object has its pen lifted using `penup()` to prevent unwanted drawing lines when it moves. It is also temporarily positioned at `(0, 0)` using `goto()`.

Conceptually, the list can be visualised as:

```python
segment_parts = [Turtle object 1, Turtle object 2, Turtle object 3]
```

**Why use a list?**

Storing the Turtle objects in a list allows the program to access and manipulate individual snake segments through their indexes. This also makes it easier to iterate through the segments when implementing snake movement, collision detection and growth.

### Step 3: Assigning Initial Snake Positions

**Objective:** Arrange the three Turtle objects into an initial horizontal snake formation.

The `starting_pos` list contains three coordinate tuples representing the initial positions of the snake's head, body and tail. Each segment is separated by 20 pixels along the X-axis.

```python
starting_pos = [(0, 0), (-20, 0), (-40, 0)]
```

The `zip()` function pairs each Turtle object stored in `segment_parts` with its corresponding coordinate tuple from `starting_pos`.

A `for` loop iterates through these paired values, allowing each Turtle object to access its assigned coordinates through:

- `coord[0]` retrieves the X-coordinate.
- `coord[1]` retrieves the Y-coordinate.

The `goto()` method then moves each Turtle object into its designated starting position.

**Expected Outcome:** Three green square segments arranged horizontally, with the head at the centre and the body and tail positioned behind it.

### Step 4: Evaluating Collisions (`eval_collision()`)

**Objective:** Detect wall collisions and self-collisions by monitoring the snake's head position against the game boundaries and its own body segments.

#### A. Wall Collision Detection

The `eval_collision()` function retrieves the snake's head position using `segment_parts[0].position()`, storing the returned coordinate tuple in `head_pos`.

The X and Y coordinates are then extracted independently using their respective tuple indexes:

- `head_pos[0]` retrieves the X-coordinate and is assigned to `head_xcor`.
- `head_pos[1]` retrieves the Y-coordinate and is assigned to `head_ycor`.

Since the game screen measures 800 × 600 pixels, the collision thresholds are established at ±380 pixels along the X-axis and ±280 pixels along the Y-axis. These thresholds provide a 20-pixel clearance from the screen edges.

Four conditional checks are implemented to detect whether the snake's head has crossed the designated boundaries:

- **Right wall:** `head_xcor >= 380`
- **Left wall:** `head_xcor <= -380`
- **Upper wall:** `head_ycor >= 280`
- **Lower wall:** `head_ycor <= -280`

When any of these conditions is satisfied, the game-over message, final score and ASCII game-over artwork are displayed in the console. The function then returns `True` to indicate that a collision has occurred.

#### B. Body and Tail Collision Detection

After the wall collision checks, the function evaluates whether the snake's head has collided with its own body or tail.

The `len(segment_parts)` function retrieves the total number of snake segments. A `for` loop iterates through the remaining segments, beginning at index 1, since index 0 is reserved for the head.

During each iteration, the `distance()` method measures the distance between the snake's head and the current body segment. The resulting distance is stored in `body_distance`.

If the measured distance falls below 15 pixels, the program identifies an overlap and displays the game-over message, final score and ASCII artwork before returning `True`.

If none of the body segments overlap with the head, the function returns `False`, indicating that no collision has been detected.

**Expected Outcome:** The function returns a Boolean value to communicate whether a collision has occurred. A collision prevents the movement function from scheduling another movement cycle.

### Step 5: Relocating Food (`relocate_food()`)

**Objective:** Generate random food coordinates within the game boundaries while preventing food from spawning inside the snake's body.

#### 1. Generating Random Coordinates

The `valid_pos` Boolean variable is initially assigned `False`.

The `while not valid_pos` loop repeatedly generates possible food positions until an unoccupied coordinate is found.

- `random.randrange(-360, 361, 20)` generates the horizontal coordinate.
- `random.randrange(-260, 261, 20)` generates the vertical coordinate.

The step value of `20` ensures that food coordinates align with the snake's 20-pixel movement grid.

#### 2. Creating the Food Position

The generated horizontal and vertical coordinates are combined into a tuple:

```python
feast_pos = (food_horizon, food_vertical)
```

This tuple represents the proposed location of the food.

The food Turtle is then moved to this proposed position using `feast.goto(feast_pos)`.

#### 3. Checking for Overlapping Positions

An empty list, `all_pos`, is created to collect the current coordinates of every snake segment.

A `for` loop iterates through `segment_parts` and retrieves each segment's position using `.position()`. These coordinates are appended to `all_pos`.

This allows the program to compare the proposed food position against the snake's occupied positions.

#### 4. Validating the Position

The condition `if feast_pos not in all_pos` checks whether the proposed food coordinate is unoccupied.

- If the coordinate is occupied, `valid_pos` remains `False`, and the loop generates another position.
- If the coordinate is unoccupied, `valid_pos` becomes `True`, allowing the loop to terminate.

**Tracing Example:**

Suppose the snake occupies these coordinates:

```python
all_pos = [(0, 0), (-20, 0), (-40, 0)]
```

**Case A: Proposed food position overlaps with the snake**

```python
feast_pos = (-20, 0)
```

Python evaluates:

```python
if feast_pos not in all_pos:
```

Since `(-20, 0)` already exists in `all_pos`, the condition evaluates to `False`.

Consequently, `valid_pos` remains `False`, and the loop continues searching.

**Case B: Proposed food position is unoccupied**

```python
feast_pos = (40, 20)
```

Since `(40, 20)` does not exist in `all_pos`, the condition evaluates to `True`.

The program then assigns:

```python
valid_pos = True
```

The `while not valid_pos` condition becomes `while not True`, which evaluates to `False`. The loop terminates because a valid position has been found.

**Expected Outcome:** The food appears at a randomly generated coordinate within the game boundaries without overlapping any snake segment.

### Step 6: Food Collision and Snake Growth (`food_collision(aux_tail)`)

**Objective:** Detect when the snake eats food, update the score, increase the snake's length, and relocate the food.

#### 1. Passing the Previous Tail Position

The function receives `aux_tail` as a parameter from `move_snake()`.

This parameter stores the snake's previous tail position before the movement loop shifts the segments. Keeping this coordinate allows the program to place a new segment at the tail's former position when food is eaten.

#### 2. Measuring the Distance Between Head and Food

A variable called `feast_headdist` is created to measure the distance between the snake's head and the food using `.distance()`.

The condition `if feast_headdist < 15` checks whether the head is close enough to the food to register a collision.

#### 3. Updating the Scoreboard

The `global score` statement allows the function to modify the existing score variable defined outside the function.

When the snake eats the food, `score += 1` increments the score by one.

The scoreboard is then refreshed:

- `scoreboard.clear()` removes the previous score display.
- `scoreboard.write()` writes the updated score.

#### 4. Creating a New Snake Segment

Once the food is eaten, a new Turtle object called `new_seg` is created.

- `shape("square")` gives the new segment a square shape.
- `color("green")` gives it the same green appearance as the existing snake.
- `penup()` prevents unwanted lines from being drawn when the segment moves.
- `goto(aux_tail)` places the new segment at the previous tail position.

The new Turtle object is then appended to `segment_parts` using `append()`. This increases the snake's length by one segment while maintaining its formation.

#### 5. Relocating the Food

Finally, `relocate_food()` is called to generate a new random food position.

The relocation function checks that the proposed position is not occupied by any snake segment before accepting it.

**Expected Outcome:** When the snake eats food, the score increases by one, the snake grows by one segment, and a new food item appears at a valid random position.

### Step 7: Coordinating Snake Movement (`move_snake()`)

**Objective:** Coordinate the movement of the snake's head, body and tail, evaluate collisions, check for food consumption, and schedule subsequent movement.

#### 1. Saving the Current Positions

Three variables are initially created to retrieve the positions of the snake's Turtle objects:

```python
head_pos = segment_parts[0].position()
body_pos = segment_parts[1].position()
aux_tail = segment_parts[-1].position()
```

- `head_pos` retrieves the head's position.
- `body_pos` retrieves the first body segment's position.
- `aux_tail` retrieves the tail's previous position.

The `aux_tail` variable is particularly important because it preserves the tail's original coordinate before the movement loop begins. This coordinate is later passed to `food_collision(aux_tail)` to allow the snake to grow when it eats food.

*Note: `head_pos` and `body_pos` are retrieved but are not currently used elsewhere in this function.*

#### 2. Moving the Body and Tail Using Reverse Iteration

The `for` loop coordinates the movement of the body and tail by iterating backwards through the `segment_parts` list.

```python
for index in range(len(segment_parts) - 1, 0, -1):
    new_x = segment_parts[index - 1].xcor()
    new_y = segment_parts[index - 1].ycor()
    segment_parts[index].goto(new_x, new_y)
```

The `range()` function uses three arguments:

- **Start:** `len(segment_parts) - 1` retrieves the last index of the list.
- **Stop:** `0` excludes index 0, which belongs to the head.
- **Step:** `-1` moves backwards through the indexes.

Reverse iteration is necessary because each segment must follow the previous position of the segment immediately ahead of it. The tail moves first, followed by the body segments, while the head is excluded from this loop.

#### 3. Tracing Example: Four-Segment Snake

Suppose the snake has four segments with the following starting positions:

| Index | Segment | Starting position |
|---:|---|---|
| 0 | Head | (0, 0) |
| 1 | Body 1 | (-20, 0) |
| 2 | Body 2 | (-40, 0) |
| 3 | Tail | (-60, 0) |

The loop evaluates:

```python
range(4 - 1, 0, -1)
```

This produces the indexes:

```python
3 → 2 → 1
```

**First iteration: `index = 3`**

```python
new_x = segment_parts[3 - 1].xcor()
new_y = segment_parts[3 - 1].ycor()
segment_parts[3].goto(new_x, new_y)
```

- The program retrieves the coordinates of index 2.
- Index 2 is currently at `(-40, 0)`.
- The tail at index 3 moves from `(-60, 0)` to `(-40, 0)`.

**Second iteration: `index = 2`**

```python
new_x = segment_parts[2 - 1].xcor()
new_y = segment_parts[2 - 1].ycor()
segment_parts[2].goto(new_x, new_y)
```

- The program retrieves the coordinates of index 1.
- Index 1 is currently at `(-20, 0)`.
- Body 2 at index 2 moves from `(-40, 0)` to `(-20, 0)`.

**Third iteration: `index = 1`**

```python
new_x = segment_parts[1 - 1].xcor()
new_y = segment_parts[1 - 1].ycor()
segment_parts[1].goto(new_x, new_y)
```

- The program retrieves the coordinates of index 0.
- The head is currently at `(0, 0)`.
- Body 1 at index 1 moves from `(-20, 0)` to `(0, 0)`.

**Result after reverse iteration:**

| Index | Segment | New position |
|---:|---|---|
| 0 | Head | (0, 0) |
| 1 | Body 1 | (0, 0) |
| 2 | Body 2 | (-20, 0) |
| 3 | Tail | (-40, 0) |

Each body segment has now inherited the previous position of the segment ahead of it. The head remains stationary during this loop.

#### 4. Moving the Head Independently

```python
segment_parts[0].forward(20)
```

Unlike the body and tail, the head moves independently by advancing 20 pixels in its current heading direction.

If the head is facing east, its position changes from `(0, 0)` to `(20, 0)`.

The resulting formation becomes:

| Segment | Final position |
|---|---|
| Head | (20, 0) |
| Body 1 | (0, 0) |
| Body 2 | (-20, 0) |
| Tail | (-40, 0) |

This completes one movement cycle for the entire snake.

#### 5. Evaluating Collisions

```python
collision_flagged = eval_collision()
```

After the snake moves, `eval_collision()` is called to evaluate possible collisions with the game boundaries and the snake's own body.

The function returns a Boolean value:

- `True`: A collision has occurred.
- `False`: No collision has been detected.

The returned value is stored in `collision_flagged`.

#### 6. Checking Food and Scheduling the Next Movement

```python
if not collision_flagged:
    food_collision(aux_tail)
    screen.ontimer(move_snake, 250)
```

The condition `if not collision_flagged` checks whether the snake has avoided a collision.

If no collision occurs:

1. `food_collision(aux_tail)` checks whether the snake has eaten food. The saved tail coordinate is passed as an argument to support snake growth.
2. `screen.ontimer(move_snake, 250)` schedules the entire `move_snake()` function to execute again after 250 milliseconds.

If a collision occurs, the condition is not satisfied. The food check and next movement scheduling are skipped, stopping the snake.

**Expected Outcome:** The snake moves continuously as its body and tail follow the preceding segments. After each movement, collisions are evaluated, food consumption is checked if the path is safe, and the next movement is scheduled after 250 milliseconds.

### Step 8: Controlling Snake Direction and Initialising Game Objects

**Objective:** Establish keyboard controls, create the food and scoreboard objects, and initiate the game loop.

#### 1. Defining Directional Controls

Four functions are created to control the snake's direction:

| Function | Direction | Heading |
|---|---|---:|
| `glid_up()` | North | 90° |
| `glid_down()` | South | 270° |
| `glif_west()` | West | 180° |
| `glif_east()` | East | 0° |

Each function uses `segment_parts[0].setheading()` to change the heading of the snake's head.

For example:

```python
def glid_up():
    segment_parts[0].setheading(90)
```

This changes the head's direction to 90 degrees, allowing it to travel north.

The other functions use the corresponding heading values to turn the snake in the remaining directions.

#### 2. Connecting Keyboard Inputs

The `screen.listen()` method enables the game screen to receive keyboard input.

The `screen.onkey()` method then connects each directional function to its corresponding WASD key.

```python
screen.onkey(glid_up, "w")
screen.onkey(glid_down, "s")
screen.onkey(glif_west, "a")
screen.onkey(glif_east, "d")
```

The first argument is the function reference, while the second argument identifies the keyboard key that triggers it.

This allows the player to control the snake's direction using W, A, S and D.

#### 3. Creating the Food Object

A new Turtle object called `feast` is created to represent the food.

Its size is reduced using:

```python
feast.shapesize(stretch_wid=0.5, stretch_len=0.5)
```

This makes the food smaller than the snake's square segments.

The `relocate_food()` function is then called to generate its initial random position while checking that it does not overlap with the snake.

The food Turtle is configured with:

- `hideturtle()` to temporarily hide it during its setup.
- `shape("circle")` to give it a circular appearance.
- `color("white")` to make it visible against the black background.
- `penup()` to prevent unwanted drawing lines.
- `showturtle()` to display the completed food object.

#### 4. Creating the Scoreboard

Another Turtle object called `scoreboard` is created to display the player's score.

It is configured using:

- `hideturtle()` to hide the Turtle cursor.
- `penup()` to prevent unwanted drawing lines.
- `color("white")` to make the score visible.
- `goto(0, 260)` to position the scoreboard near the top centre of the screen.

The alignment and font are configured using:

```python
ALIGNMENT = "center"
FONT = ("Courier", 12, "normal")
```

Finally, `scoreboard.write()` displays the initial score:

```python
scoreboard.write(f"Score:{score}", align=ALIGNMENT, font=FONT)
```

#### 5. Initiating the Game Loop

The game begins with:

```python
move_snake()
```

This initiates the first movement cycle. Subsequent movements are scheduled through `screen.ontimer()` inside the `move_snake()` function.

The `screen.mainloop()` method keeps the graphical game window running and responsive to keyboard input.

**Expected Outcome:** The game window displays the snake, food and scoreboard. The player can control the snake using WASD keys, collect food, increase the score and attempt to survive without colliding with the walls or its own body.

## 4. Final Project Outcome

The completed Snake Game combines Python's Turtle graphics, lists, loops, conditional statements, functions, Boolean logic and random coordinate generation.

Through this project, I practised:

- Creating and managing multiple Turtle objects using lists.
- Accessing objects through list indexes.
- Using `zip()` to pair objects with coordinate tuples.
- Implementing reverse iteration to coordinate snake movement.
- Using Boolean conditions to evaluate collisions and validate food positions.
- Passing arguments between functions to support snake growth.
- Updating the scoreboard dynamically.

Further clarification on snake game
-screen.tracer(0) disable screen automation when navigating changes
-screen.updates() will manually decide the timing of when you display the latest updates
-screen.ontimer(function_reference,ontimer=250)
- Using `ontimer()` to schedule repeated game movement.
- Connecting keyboard inputs to directional controls.

This project helped me practise how different Python concepts can work together to produce an interactive game.
