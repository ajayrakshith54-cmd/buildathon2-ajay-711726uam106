# Event Day

> Keep this page open all day: the plan, the rules, cheat sheets for all 3 tools, and project ideas.

---

## 🗓️ The day

1. **Kickoff**
2. ⚡ **Streamlit** type-along → push (a must)
3. 🌐 **Flask** type-along → push (a must)
4. 🎮 **Pygame** type-along → push (a must)
5. 💡 **Choose** your tool and your idea
6. 🔨 **Build** your project
7. 📤 **Final push** and the **After form**

At each part, tell your AI tutor where you are: `Session 1 started`, `Session 1 done`, `Project: Flask`, `Final push` ([all keywords](04-AI-TUTOR-GUIDE.md#keywords-tell-your-tutor-where-you-are)).

Your trainer tells you the times. Fell behind in a session? Copy the step you missed from the session notes in `learn/`.

⭐ **Practice is optional, with bonus points:** after a session if you have time, or after the Buildathon ([9 exercises](03-PRACTICE.md), in `practice/`). Push each one you finish.

📤 **After each session, save your work to GitHub** (stop your app first). From any folder in your repo:
```powershell
# Add, save and upload everything you changed
git add -A
git commit -m "Session 1"
git push
```

---

## 📏 Rules

1. **Solo:** everyone builds their own project.
2. Use **one** tool: Streamlit, Flask **or** Pygame, in its `project-…` folder.
3. **Your code, your typing.** The AI tutor helps with setup, GitHub, errors and hints, but **you write your project**. Keep AI autocomplete **off**. Be ready to explain any line.
4. **Don't change the kit files** (the guides, `learn/`, `docs/`, the AI tutor rules, `check_setup.py`, `.vscode/`, `.github/`).
5. **Stuck?** Ask your AI tutor or a neighbour, then raise your hand.

---

## 🚀 Start your project

Your repo already has **three project folders that work**. Pick the **one** for your tool:

| Tool | Your project folder | Main file | Run it with |
|---|---|---|---|
| ⚡ Streamlit | `project-streamlit/` | `app.py` | `streamlit run app.py` |
| 🌐 Flask | `project-flask/` | `app.py` + `templates/` + `static/` | `python app.py` |
| 🎮 Pygame | `project-pygame/` | `game.py` | `python game.py` |

```powershell
# From the main repo folder, go into YOUR project folder (pick the one for your tool)
cd project-streamlit
```
```powershell
# Run it once to check it works, before you change anything (Streamlit example)
streamlit run app.py
```
Then:
1. Read the **`TODO`** comments in the main file. They show where your idea goes.
2. Change the title and the example parts into **your** project, step by step. Run it after every change.
3. Leave the other two project folders as they are.

### 🚦 Build in small steps

| Step | You should have… |
|---|---|
| 🟢 **It runs** | Your app or game opens and shows *something* of your own |
| 🔵 **Core works** | Your main feature works from start to finish |
| 🟣 **Done** | Pushed to GitHub, with your project README filled in |

**Push after every step**, so your work is safe even if your laptop dies:
```powershell
# Add, save and upload everything you changed
git add -A
git commit -m "Project: it runs"
git push
```
Or ask your AI tutor: *"Help me push my work to GitHub."*

> 💡 **Golden rule:** get something small working first, *then* add features. A simple app that works beats a big one that crashes.

---

## ⚡ Streamlit cheat sheet

```powershell
# Start your Streamlit app (from inside the folder that has app.py). Stop it with Ctrl+C
streamlit run app.py
```
Every time you click something, **the whole script runs again from the top.**

```python
import streamlit as st

# --- Text ---
st.title("Big title")
st.header("Section")
st.write("Anything: text, numbers, lists, tables")
st.markdown("**bold** and *italic*")

# --- Inputs (each one returns the current value) ---
name   = st.text_input("Name")
age    = st.number_input("Age", min_value=0, max_value=120, value=18)
level  = st.slider("Level", 1, 10, 5)
dept   = st.selectbox("Department", ["CSE", "ECE", "MECH"])
choice = st.radio("Pick one", ["Yes", "No"])
agree  = st.checkbox("I agree")
when   = st.date_input("Date")

# --- Buttons ---
if st.button("Submit"):
    st.write("Clicked!")

# --- Messages ---
st.success("Done!")
st.error("Oops")
st.warning("Careful")
st.info("FYI")
st.balloons()          # 🎈 celebration

# --- Layout ---
col1, col2 = st.columns(2)
col1.metric("Score", 42)
with st.sidebar:
    st.write("Sidebar stuff")
tab1, tab2 = st.tabs(["Home", "Stats"])

# --- Data and charts ---
data = {"Subject": ["Maths", "Physics"], "Marks": [88, 76]}
st.table(data)
st.bar_chart(data, x="Subject", y="Marks")

# --- Remember values between reruns ---
if "score" not in st.session_state:
    st.session_state.score = 0
if st.button("+1"):
    st.session_state.score += 1
st.write("Score:", st.session_state.score)
```

---

## 🌐 Flask cheat sheet

```powershell
# Start your Flask web server (from inside the folder that has app.py). Stop it with Ctrl+C
python app.py
```
Then open **http://127.0.0.1:8000** in your browser. With `debug=True`, saving your file restarts the server automatically.

**app.py**
```python
from flask import Flask, render_template, request, redirect

app = Flask(__name__)
tasks = []                                   # a simple list instead of a database

@app.route("/")                              # URL → function
def home():
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])         # form sends data here
def add():
    task = request.form.get("task")
    if task:
        tasks.append(task)
    return redirect("/")                     # go back to the home page

@app.route("/hello/<name>")                  # variable in the URL
def hello(name):
    return f"<h1>Hello {name}!</h1>"

if __name__ == "__main__":
    app.run(debug=True, port=8000)
```

**templates/index.html** (Jinja2: `{{ }}` shows a value, `{% %}` is logic)
```html
<h1>My Tasks</h1>
<form action="/add" method="post">
  <input name="task" placeholder="New task">
  <button>Add</button>
</form>
<ul>
  {% for t in tasks %}
    <li>{{ t }}</li>
  {% else %}
    <li>No tasks yet!</li>
  {% endfor %}
</ul>
{% if tasks|length > 3 %}<p>Busy day!</p>{% endif %}
```

**Folder layout:** `app.py`, then `templates/` (HTML files), then `static/` (CSS and images).
CSS link: `<link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">`

> ⚠️ Data in a Python list disappears when the server restarts. That's fine for today!

---

## 🎮 Pygame cheat sheet

```powershell
# Start your game (from inside the folder that has game.py). Close the window to stop
python game.py
```

```python
import pygame, random
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

player = pygame.Rect(375, 540, 60, 20)       # x, y, width, height
ball = pygame.Rect(random.randint(0, 780), 0, 20, 20)
score = 0

running = True
while running:                                # THE GAME LOOP
    # 1. EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            print("Space pressed once")

    # 2. UPDATE
    keys = pygame.key.get_pressed()           # keys being held down
    if keys[pygame.K_LEFT]:  player.x -= 7
    if keys[pygame.K_RIGHT]: player.x += 7
    ball.y += 5                               # fall down
    if player.colliderect(ball):              # COLLISION!
        score += 1
        ball.topleft = (random.randint(0, 780), 0)
    if ball.y > 600:                          # missed it
        ball.topleft = (random.randint(0, 780), 0)

    # 3. DRAW
    screen.fill((20, 20, 30))
    pygame.draw.rect(screen, (0, 200, 255), player)
    pygame.draw.ellipse(screen, (255, 200, 0), ball)
    screen.blit(font.render(f"Score: {score}", True, (255, 255, 255)), (10, 10))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
```

| Want to… | Use |
|---|---|
| Draw a circle | `pygame.draw.circle(screen, color, (x, y), radius)` |
| Draw a line | `pygame.draw.line(screen, color, (x1, y1), (x2, y2), width)` |
| Load an image | `img = pygame.image.load("ship.png")`, then `screen.blit(img, rect)` |
| Keep inside window | `player.clamp_ip(screen.get_rect())` |
| Timer in seconds | `seconds = pygame.time.get_ticks() // 1000` |
| Many falling things | Keep a **list of Rects** and loop over it |

**Colours (R, G, B):** white `(255,255,255)` · black `(0,0,0)` · red `(255,60,60)` · green `(60,220,120)` · blue `(60,140,255)` · yellow `(255,210,0)`

---

## 💡 Project ideas

Pick one, **or bring your own**. ⭐ = start here · ⭐⭐ = more challenge · ⭐⭐⭐ = stretch.
Each idea has a **level-up** feature to add if you finish early.

### ⚡ Streamlit
| Idea | Level | Level-up |
|---|---|---|
| **CGPA / marks calculator**: enter marks, get grades and an average | ⭐ | Bar chart of subjects + "target score needed" |
| **Unit converter**: length, temperature, currency (fixed rates) | ⭐ | Conversion history in session_state |
| **BMI & health tips app** | ⭐ | Different tip for each category + metric cards |
| **Quiz app**: 5 MCQs on any topic, with a score at the end | ⭐⭐ | Random order, timer, balloons for full marks |
| **Expense tracker**: add expenses, see the total by category | ⭐⭐ | Pie or bar chart + budget warning |
| **Study planner**: subjects + exam dates, shows days left | ⭐⭐ | Daily hours split by days left |
| **Password strength checker** | ⭐⭐ | Strong password generator |
| **Mood journal**: pick a mood each day, see the trend | ⭐⭐ | Line chart + a motivational quote by mood |
| **Library / canteen menu & bill calculator** | ⭐⭐ | Discount coupons, GST, downloadable bill |
| **Mini data explorer**: upload a CSV, see stats and charts | ⭐⭐⭐ | Filters with selectbox/slider |

### 🌐 Flask
| Idea | Level | Level-up |
|---|---|---|
| **Personal portfolio**: Home / About / Projects / Contact pages | ⭐ | Contact form that shows a "thank you" page |
| **Feedback form**: submit feedback, see all feedback on a page | ⭐ | Star rating + average rating |
| **To-do list**: add and delete tasks | ⭐⭐ | Mark done ✔, count pending tasks |
| **College event registration**: register, see the list of registered students | ⭐⭐ | Max seats, "event full" message |
| **Quote of the day**: random quote each refresh, by category | ⭐ | Users can submit their own quotes |
| **Recipe book**: list of recipes, click one for details (`/recipe/<id>`) | ⭐⭐ | Search box |
| **Simple quiz website**: one question per page | ⭐⭐⭐ | Score page at the end |
| **Lost & found board for campus** | ⭐⭐ | Filter by "lost" or "found" |
| **Birthday countdown**: enter a date, see the days left | ⭐ | Fun message per range |
| **URL-based calculator**: `/add/5/3` returns 8 | ⭐ | A nice HTML form version |

### 🎮 Pygame
| Idea | Level | Level-up |
|---|---|---|
| **Catch the falling fruit**: a basket catches objects | ⭐ | Lives ❤️❤️❤️, speed increases |
| **Dodge the blocks**: avoid falling obstacles, survive longer | ⭐ | High score, timer |
| **Click the target**: circles appear, click them fast | ⭐ | 30-second timer, accuracy % |
| **Two-player paddle ball**: W/S vs ↑/↓ | ⭐⭐ | Score to 5 wins, ball speeds up |
| **Maze runner**: move through walls to reach the goal | ⭐⭐ | Coins to collect, 2 levels |
| **Space shooter**: ship shoots bullets at falling rocks | ⭐⭐⭐ | Explosions, waves |
| **Reaction-time tester**: press SPACE when the screen turns green | ⭐ | Average of 5 tries |
| **Typing speed game**: type falling words before they land | ⭐⭐⭐ | Words per minute |
| **Memory flash**: remember a colour sequence | ⭐⭐ | Longer sequence each round |
| **Gravity jumper**: jump over obstacles (SPACE) | ⭐⭐ | Increasing speed, score |

---

## 📤 Before you leave

- [ ] Fill in your project's `README.md` (what it does, how to run it). Add a `screenshot.png` if you can.
- [ ] Final push: `git add -A` → `git commit -m "Final"` → `git push`. Check your repo on github.com.
- [ ] Fill in the **After form** (link on the board): your repo link, your project and your feedback.

---

## 🧯 Quick fixes

| Error | Usually means |
|---|---|
| `IndentationError` | Spaces don't line up. Every line inside an `if`, `for` or `def` needs the same indent. |
| `NameError: name 'x' is not defined` | Spelling mistake, or you used it before creating it |
| `ModuleNotFoundError` | The venv isn't active. Look for `(.venv)` in the terminal. |
| `TypeError: can only concatenate str` | Use an f-string: `f"Score: {score}"` |
| Streamlit: the value resets on every click | Use `st.session_state` |
| Streamlit: `'method' object is not iterable` | Don't name things `st.session_state.items` / `.keys` / `.values` (those names are taken). Use `.entries`, `.tasks`, `.scores`… |
| Streamlit: `StreamlitDuplicateElementId` | Two buttons or inputs have the **same label**. Change one label, or add `key="something_unique"` |
| Flask: `TemplateNotFound` | The HTML file must be inside a folder named exactly `templates` |
| Flask: `405 Method Not Allowed` | Add `methods=["POST"]` to the route |
| Pygame window freezes / "Not responding" | You forgot the `for event in pygame.event.get():` loop |
| Pygame: things leave trails | Call `screen.fill(...)` at the start of DRAW |
| Pygame: nothing appears | You forgot `pygame.display.flip()` |

**Good luck, and have fun building! 🚀**
