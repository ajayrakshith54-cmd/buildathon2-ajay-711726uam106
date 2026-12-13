# Session 3 · Pygame: Catch the Ball

> 🖥️ **Slides:** [Pygame slides](../docs/slides/pygame-slides.html) (on the website: press → to step through the code line by line, **F** for fullscreen)
> **Your file:** `session3/catch.py` · **Fell behind?** Copy the step you missed, or the full code at the end.
> 🤖 **Tell your AI tutor:** `Session 3 started` (at the start) and `Session 3 done` (at the end).

**You'll learn:** the **game loop** (events → update → draw), screen coordinates, keyboard movement, collisions and a score.

---

## The big ideas

```
while running:            ← 60 times every second!
   1. EVENTS   what did the player do?
   2. UPDATE   move things, check hits, change the score
   3. DRAW     clear the screen → draw everything → show it
```

```
(0,0) ─────────── x grows → ──── (800,0)
  │
  y grows ↓            🟡 ball: y gets BIGGER as it falls
  │
(0,600)                  ▬▬ paddle             (800,600)
```

Colours are **(Red, Green, Blue)**, each from 0 to 255: `(255, 0, 0)` is red, `(255, 255, 255)` is white.

---

## Step 1: A window that stays open

Create `session3/catch.py`:

```python
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball")
clock = pygame.time.Clock()

running = True
while running:
    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # DRAW
    screen.fill((20, 20, 35))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
```

```powershell
# Go into the session3 folder (from the main repo folder; from session2 use: cd ../session3)
cd session3

# Run the game. A window opens: close it to stop
python catch.py
```

**What it means:**
- `while running:` is the **game loop**. It repeats until you close the window.
- The `for event` loop checks what the player did. Without it, the window **freezes** ("Not Responding").
- `fill` paints the background, `flip` **shows** the new picture, and `tick(60)` keeps it at 60 frames a second.

---

## Step 2: The paddle, moved by the keyboard

**Before** the `while` loop:
```python
paddle = pygame.Rect(350, 550, 100, 20)    # x, y, width, height
```
Inside the loop, **after** EVENTS:
```python
    # UPDATE
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        paddle.x -= 8
    if keys[pygame.K_RIGHT]:
        paddle.x += 8
    paddle.clamp_ip(screen.get_rect())     # stay inside the window
```
In DRAW, **after** `fill` and **before** `flip`:
```python
    pygame.draw.rect(screen, (0, 200, 255), paddle, border_radius=6)
```

**What it means:** a `Rect` is a rectangle that knows its position and size. `get_pressed()` tells you which keys are **held down** right now. Left = x gets smaller, right = x gets bigger.

---

## Step 3: A falling ball

At the very top, add `import random`. **Before** the loop:
```python
ball = pygame.Rect(random.randint(0, WIDTH - 30), 0, 30, 30)
ball_speed = 5
```
In UPDATE:
```python
    ball.y += ball_speed
    if ball.top > HEIGHT:                  # fell off the bottom
        ball.topleft = (random.randint(0, WIDTH - 30), 0)
```
In DRAW (after `fill`):
```python
    pygame.draw.ellipse(screen, (255, 200, 0), ball)
```

**What it means:** falling means **adding** to y. When the ball goes below the window, it goes back to the top at a random x. If you see a yellow **smear**, your `screen.fill(...)` isn't inside the loop: clear → draw → flip, every frame.

---

## Step 4: Collision + score

**Before** the loop:
```python
score = 0
font = pygame.font.SysFont(None, 40)
```
In UPDATE (after the ball moves):
```python
    if paddle.colliderect(ball):           # caught it!
        score += 1
        ball.topleft = (random.randint(0, WIDTH - 30), 0)
```
In DRAW (before `flip`):
```python
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))
```

**What it means:** `colliderect` asks "**are these two rectangles touching?**". In Pygame, text is a picture: `render` makes it, and `blit` sticks it on the screen at (10, 10).

---

## Step 5: Count the misses

**Before** the loop, add `missed = 0`. Change the "fell off the bottom" part:
```python
    if ball.top > HEIGHT:
        missed += 1
        ball.topleft = (random.randint(0, WIDTH - 30), 0)
```
And the text:
```python
    text = font.render(f"Score: {score}   Missed: {missed}", True, (255, 255, 255))
```

You now have a complete game in about 50 lines! 🎉

---

## 🎨 Make it yours (pick one)
1. **Harder and harder:** in the catch block, add `ball_speed += 1`.
2. **Game over:** when `missed == 3`, show "GAME OVER" and stop the ball (hint: put `if missed < 3:` around UPDATE).
3. **Your theme:** your colours and paddle size. A basket 🧺 catching mangoes 🥭?
4. ⭐ **Two balls:** a second ball with a different speed and colour.

<details>
<summary><b>Show the full code at the end of the session</b></summary>

```python
import random

import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball")
clock = pygame.time.Clock()

paddle = pygame.Rect(350, 550, 100, 20)
ball = pygame.Rect(random.randint(0, WIDTH - 30), 0, 30, 30)
ball_speed = 5

score = 0
missed = 0
font = pygame.font.SysFont(None, 40)

running = True
while running:
    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # UPDATE
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        paddle.x -= 8
    if keys[pygame.K_RIGHT]:
        paddle.x += 8
    paddle.clamp_ip(screen.get_rect())

    ball.y += ball_speed

    if paddle.colliderect(ball):
        score += 1
        ball_speed += 1
        ball.topleft = (random.randint(0, WIDTH - 30), 0)

    if ball.top > HEIGHT:
        missed += 1
        ball.topleft = (random.randint(0, WIDTH - 30), 0)

    # DRAW
    screen.fill((20, 20, 35))
    pygame.draw.rect(screen, (0, 200, 255), paddle, border_radius=6)
    pygame.draw.ellipse(screen, (255, 200, 0), ball)
    screen.blit(font.render(f"Score: {score}   Missed: {missed}", True, (255, 255, 255)), (10, 10))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
```

</details>

---

## 🔴 Problems you might see

| You see | It means | Fix |
|---|---|---|
| Window "Not Responding" | Events aren't checked | Keep the `for event in pygame.event.get():` loop |
| A smear or trail | The screen isn't cleared | `screen.fill(...)` at the start of DRAW, inside the loop |
| Nothing shows up | Drawn after `flip`, or no `flip` | Order: fill → draw → **flip** |
| `ModuleNotFoundError: pygame` | The venv isn't active | Look for `(.venv)` |
| `IndentationError` | Code isn't lined up inside the loop | Everything in the loop is 4 spaces in |

Pygame errors show in the **terminal**, not in the game window.

---

## 📤 Push your session

Close the game window. These commands work from any folder inside your repo:

```powershell
# Add, save and upload your session code
git add -A
git commit -m "Session 3: catch the ball"
git push
```

**Practice ⭐ (optional, bonus points):** exercises P1–P3 in [03-PRACTICE.md](../03-PRACTICE.md), after this session if you have time, or after the Buildathon. They go in `practice/`, not in your session folder, then choose your project tool!
