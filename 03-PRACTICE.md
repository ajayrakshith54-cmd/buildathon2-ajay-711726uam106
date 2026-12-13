# Buildathon 2: Practice Exercises

> **Optional, with bonus points ⭐.** The **sessions are a must** (you type along with your trainer in `session1/`–`session3/`). Practice is **extra**: every exercise you finish and push to your fork earns **bonus points**.
> **When:** after a session if you have time, or **after the Buildathon**. No homework before the event: only *Get ready*.
> **Where:** in the **`practice/`** folder of your repo. Every exercise already has its own file.
> **Then:** **push your practice** (see the end of this page). Your trainer can see it on GitHub.

## How the levels work

| Level | What you get | What you do |
|---|---|---|
| 🟢 **Easy** | The **full code** below | **Type** it (don't paste: typing is how you learn), run it, then do **"Your turn"** |
| 🟡 **Medium** | A **starter file** with **TODO hints**. **No solution!** | **Write it yourself**, one TODO at a time. Stuck? Ask your AI tutor for **one hint** |
| 🔴 **Hard** | The **full code** + **"How it works"** | Copy it, read how it works, run it, then do **"Your turn"** |

**"Your turn"** is a small change you make yourself. It's what makes the file **yours**.

| Tool | 🟢 Easy | 🟡 Medium | 🔴 Hard |
|---|---|---|---|
| ⚡ Streamlit | `practice/streamlit/s1_greeter.py` | `practice/streamlit/s2_marks.py` | `practice/streamlit/s3_counter.py` |
| 🌐 Flask | `practice/flask/f1_two_pages/app.py` | `practice/flask/f2_square/app.py` | `practice/flask/f3_food_form/app.py` + `templates/food.html` |
| 🎮 Pygame | `practice/pygame/p1_bounce.py` | `practice/pygame/p2_click_counter.py` | `practice/pygame/p3_colour_change.py` |

---

## ⚡ Streamlit

```powershell
# Go into the Streamlit practice folder (from the main repo folder)
cd practice/streamlit
```

### 🟢 Exercise S1: Greeter (Easy)
A name box + a language dropdown (English / Tamil / Hindi). The button shows a greeting in the chosen language.

**File:** `practice/streamlit/s1_greeter.py` · **Type this:**

```python
import streamlit as st

st.title("👋 Greeter")

greetings = {"English": "Hello", "Tamil": "Vanakkam", "Hindi": "Namaste"}

name = st.text_input("Your name")
language = st.selectbox("Language", list(greetings.keys()))

if st.button("Greet me"):
    if name:
        st.success(f"{greetings[language]}, {name}! 🙏")
    else:
        st.warning("Please type your name first.")
```

```powershell
# Run it. It opens in the browser (Ctrl+C in the terminal to stop)
streamlit run s1_greeter.py
```

**✏️ Your turn:** add a 4th language, and `st.balloons()` after the greeting.

### 🟡 Exercise S2: Marks table (Medium)
Three number inputs (Maths, Physics, Chemistry). Show the **average** with `st.metric` and a **bar chart** of the marks.

**File:** `practice/streamlit/s2_marks.py`. The starter code runs already. **Follow the TODOs in the file.**

```powershell
# Run the starter. Keep it running: save the file after each TODO and watch the page update
streamlit run s2_marks.py
```

**✅ It works when:** you see 3 number boxes side by side, an "Average" number that changes when you change a mark, and a bar chart with 3 bars.

> 🤖 **Stuck?** Ask your AI tutor: *"I'm on TODO 2 of practice S2. Here's my code: (paste). Give me one hint, not the answer."*

### 🔴 Exercise S3: Counter with reset (Hard)
Two buttons, **+1** and **Reset**. The count must **not** reset by itself when you click.

**File:** `practice/streamlit/s3_counter.py` · **Copy this:**

```python
import streamlit as st

st.title("🔢 Counter")

if "count" not in st.session_state:      # only on the very first run
    st.session_state.count = 0

col1, col2 = st.columns(2)
if col1.button("+1"):
    st.session_state.count += 1
if col2.button("Reset"):
    st.session_state.count = 0

st.metric("Count", st.session_state.count)
```

```powershell
# Run it
streamlit run s3_counter.py
```

**🧠 How it works:**
- Streamlit **reruns the whole file** on every click. A normal variable like `count = 0` would go back to 0 every time.
- `st.session_state` is Streamlit's **memory**: what you store there survives the reruns.
- `if "count" not in st.session_state:` is only true on the very **first** run, so the count starts at 0 only once.
- Each button is `True` only in the run right after it was clicked, so `+= 1` happens once per click.

**✏️ Your turn:** add a **−1** button that never goes below 0. *(Hint: only subtract if the count is more than 0.)*

---

## 🌐 Flask

Each Flask exercise has its **own folder** with its own `app.py`. Run it from inside that folder, then open **http://127.0.0.1:8000**. Stop it with `Ctrl+C` before you start the next one.

### 🟢 Exercise F1: Two pages (Easy)
Pages `/` and `/about`, each with a link to the other.

**File:** `practice/flask/f1_two_pages/app.py` · **Type the two routes** where the file says so:

```python
@app.route("/")
def home():
    return "<h1>Home</h1><p>Welcome!</p><a href='/about'>About me</a>"


@app.route("/about")
def about():
    return "<h1>About</h1><p>I am learning Flask.</p><a href='/'>Home</a>"
```

```powershell
# Go into the exercise folder (from the main repo folder), then start the server
cd practice/flask/f1_two_pages
python app.py
```

**✏️ Your turn:** add a third page, `/hobbies`, and link to it from the home page.

### 🟡 Exercise F2: Square of a number (Medium)
Visiting `/square/7` shows `7 × 7 = 49`. Any number should work.

**File:** `practice/flask/f2_square/app.py`. The home page works already. **Follow the TODOs in the file.**

```powershell
# Go into the exercise folder (from the main repo folder), then start the server
cd practice/flask/f2_square
python app.py
```

**✅ It works when:** `/square/7` shows `7 × 7 = 49`, `/square/12` shows `12 × 12 = 144`, and there's a link back home.

> 🤖 **Stuck?** Ask your AI tutor: *"I'm on TODO 1 of practice F2. Here's my code: (paste). Give me one hint, not the answer."*

### 🔴 Exercise F3: Favourite food form (Hard)
A page with a form asking for your favourite food. After you submit, it shows *"Nice, biryani is tasty!"*. It uses a **template**.

**Files:** `practice/flask/f3_food_form/app.py` and `practice/flask/f3_food_form/templates/food.html` · **Copy these:**

`app.py`:
```python
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    food = None
    if request.method == "POST":
        food = request.form.get("food", "").strip()
    return render_template("food.html", food=food)


if __name__ == "__main__":
    app.run(debug=True, port=8000)
```

`templates/food.html`:
```html
<!DOCTYPE html>
<html>
<head><title>Favourite food</title></head>
<body>
  <h1>🍛 Favourite food</h1>

  <form method="post">
    <input name="food" placeholder="Your favourite food" required>
    <button type="submit">Tell me</button>
  </form>

  {% if food %}
    <p>Nice, <strong>{{ food }}</strong> is tasty!</p>
  {% endif %}
</body>
</html>
```

```powershell
# Go into the exercise folder (from the main repo folder), then start the server
cd practice/flask/f3_food_form
python app.py
```

**🧠 How it works:**
- The **same URL** `/` does two jobs. **GET** (you open the page): `food` stays `None`, so you see only the form. **POST** (you click the button): `food` gets what you typed.
- `methods=["GET", "POST"]` lets the route accept both. Without `"POST"`, clicking the button gives **405 Method Not Allowed**.
- `request.form.get("food", "")` reads the box with `name="food"`. The two names must match.
- `render_template` sends `food.html` and gives it the variable `food`. In the HTML, `{% if food %}` shows the message only after a submit, and `{{ food }}` prints the value.

**✏️ Your turn:** add a dropdown for *breakfast / lunch / dinner* (`<select name="meal">`) and show it in the message: *"Nice, biryani for lunch!"*

---

## 🎮 Pygame

```powershell
# Go into the Pygame practice folder (from the main repo folder). Close the game window to stop a game
cd practice/pygame
```

### 🟢 Exercise P1: Bouncing ball (Easy)
A ball moves diagonally and **bounces** off all 4 walls.

**File:** `practice/pygame/p1_bounce.py` · **Type this** (after the `import pygame` line):

```python
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bouncing Ball")
clock = pygame.time.Clock()

ball = pygame.Rect(100, 100, 40, 40)
dx, dy = 5, 4                        # speed in x and y

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    ball.x += dx
    ball.y += dy
    if ball.left <= 0 or ball.right >= WIDTH:
        dx = -dx                     # bounce off left/right walls
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        dy = -dy                     # bounce off top/bottom walls

    screen.fill((20, 20, 35))
    pygame.draw.ellipse(screen, (255, 200, 0), ball)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
```

```powershell
# Run it
python p1_bounce.py
```

**✏️ Your turn:** make the ball bigger and faster, and give it your favourite colour.

### 🟡 Exercise P2: Click counter (Medium)
Count mouse clicks anywhere in the window, and show the count as text in the middle.

**File:** `practice/pygame/p2_click_counter.py`. The window opens already. **Follow the TODOs in the file.**

```powershell
# Run the starter, then run it again after each TODO
python p2_click_counter.py
```

**✅ It works when:** the window shows "Clicks: 0" in the middle, and the number goes up by exactly 1 for every click.

> 🤖 **Stuck?** Ask your AI tutor: *"I'm on TODO 1 of practice P2. Here's my code: (paste). Give me one hint, not the answer."*

### 🔴 Exercise P3: Colour change (Hard)
The background changes to a random colour each time you press **SPACE**.

**File:** `practice/pygame/p3_colour_change.py` · **Copy this** (after the two `import` lines):

```python
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Press SPACE")
clock = pygame.time.Clock()

color = (30, 30, 46)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

    screen.fill(color)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
```

```powershell
# Run it
python p3_colour_change.py
```

**🧠 How it works:**
- `color` is a variable that holds (Red, Green, Blue). The DRAW part fills the screen with whatever is in it, 60 times a second.
- `KEYDOWN` happens **once per key press**. That's why one press = one new colour. (`pygame.key.get_pressed()` would change it 60 times a second while you hold the key.)
- `event.key == pygame.K_SPACE` checks **which** key it was.
- `random.randint(0, 255)` picks a random number for each of R, G and B.

**✏️ Your turn:** press **R** for red, **G** for green, **B** for blue. *(Hint: `pygame.K_r` is the R key.)*

---

## 📤 Push your practice

Stop any running app first. These commands work from **any folder inside your repo**:

```powershell
# Add all your changed files to the next snapshot
git add -A

# Save the snapshot with a message
git commit -m "Practice: Streamlit S1-S3"

# Upload it to your repo on GitHub
git push
```

Check on github.com: open your repo, then the `practice` folder. Your files should be there with **your** code.

---

## ✅ Done practising?

Pick the tool you liked most, and build your project in its folder: `project-streamlit/`, `project-flask/` or `project-pygame/`. See **"Start your project"** in `02-BUILDATHON-DAY-GUIDE.md`.
