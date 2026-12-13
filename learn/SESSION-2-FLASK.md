# Session 2 · Flask: Guestbook website

> 🖥️ **Slides:** [Flask slides](../docs/slides/flask-slides.html) (on the website: press → to step through the code line by line, **F** for fullscreen)
> **Your files:** `session2/app.py` and `session2/templates/index.html` · **Fell behind?** Copy the step you missed, or the full code at the end.
> 🤖 **Tell your AI tutor:** `Session 2 started` (at the start) and `Session 2 done` (at the end).

**You'll learn:** how the web works (**request → route → response**), routes, templates, and forms that send data with POST.

---

## The big idea: request → route → response

```
 BROWSER                               FLASK (app.py)
  You type 127.0.0.1:8000/about  ──▶   @app.route("/about")
                                       def about():
  Page appears                   ◀──       return "<h1>About</h1>"
```

- **GET** = "give me a page" (typing a URL, clicking a link).
- **POST** = "here is some data" (submitting a form).

---

## Step 1: The first route

Create `session2/app.py`:

```python
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Hello from Flask! 👋</h1>"


if __name__ == "__main__":
    app.run(debug=True, port=8000)
```

```powershell
# Go into the session2 folder (from the main repo folder; from session1 use: cd ../session2)
cd session2

# Start the web server, then open http://127.0.0.1:8000 (Ctrl+C to stop)
python app.py
```

**What it means:**
- `app = Flask(__name__)` creates your web app.
- `@app.route("/")` means: "when someone visits the home page `/`, run the function below and send back what it **returns**".
- `debug=True`: the server restarts when you save, and errors show in the browser. We use **port 8000**.

---

## Step 2: More routes + a URL variable

Add these **above** the `if __name__ ...` line:

```python
@app.route("/about")
def about():
    return "<h1>About</h1><p>Made at Buildathon 2</p><a href='/'>Home</a>"


@app.route("/hello/<name>")
def hello(name):
    return f"<h1>Hello, {name}! 👋</h1><a href='/'>Home</a>"
```

**What it means:**
- More pages = more routes. Each route has its own function (with a different name).
- `<name>` is a **blank in the URL**: `/hello/Priya` puts `"Priya"` into the variable `name`.
- A URL with no route gives **404 Not Found**.

---

## Step 3: Templates (real HTML files)

Create the folder `session2/templates` (plural, exactly) and the file `session2/templates/index.html`:

```html
<!DOCTYPE html>
<html>
<head><title>Guestbook</title></head>
<body>
  <h1>📖 Buildathon Guestbook</h1>
  <p><a href="/about">About</a> · <a href="/hello/Buildathon">Say hello</a></p>
  <p>There are {{ messages|length }} messages.</p>
</body>
</html>
```

Change the top of `app.py` and the home route:

```python
from flask import Flask, render_template

app = Flask(__name__)
messages = []


@app.route("/")
def home():
    return render_template("index.html", messages=messages)
```

**What it means:**
- `render_template` sends an HTML file from the `templates` folder.
- `messages=messages` gives the list to the HTML. In HTML, `{{ ... }}` means "Python, fill this in".
- ⚠️ **TemplateNotFound** = the folder isn't named exactly `templates`, or isn't next to `app.py`.

---

## Step 4: A form that sends data (POST)

In `index.html`, add this inside `<body>`, below the links:

```html
  <form action="/sign" method="post">
    <input name="name" placeholder="Your name" required>
    <textarea name="message" placeholder="Write something nice…" required></textarea>
    <button type="submit">Sign the guestbook</button>
  </form>
```

In `app.py`, add `request` to the import, and add this route:

```python
from flask import Flask, render_template, request


@app.route("/sign", methods=["POST"])
def sign():
    name = request.form.get("name")
    message = request.form.get("message")
    return f"Got it! {name} says: {message}"
```

**What it means:**
- The form sends its data to `/sign` using **POST**.
- `methods=["POST"]` lets the route accept it. Without it: **405 Method Not Allowed**.
- `request.form.get("name")` reads the box with `name="name"`. The names in HTML and Python **must match**.

---

## Step 5: Save the messages and show them

Change `sign()` to store the message and go back home (and add `redirect` to the import):

```python
from flask import Flask, render_template, request, redirect


@app.route("/sign", methods=["POST"])
def sign():
    name = request.form.get("name", "").strip()
    message = request.form.get("message", "").strip()
    if name and message:
        messages.append({"name": name, "message": message})
    return redirect("/")
```

In `index.html`, replace the "There are … messages" line, and add this below the form:

```html
  <h2>Messages ({{ messages|length }})</h2>
  {% for m in messages|reverse %}
    <p><strong>{{ m.name }}</strong>: {{ m.message }}</p>
  {% else %}
    <p>No messages yet. Be the first!</p>
  {% endfor %}
```

**What it means:**
- `messages.append({...})` adds a dictionary (name + message) to the list. `redirect("/")` sends the browser back home, so it shows the new message.
- `{% for %} … {% endfor %}` is a loop inside HTML. `{{ }}` **shows** a value, and `{% %}` is **logic**.
- Messages vanish when the server restarts (for example, when you save `app.py`): a Python list lives only while the server runs. Real sites use a database.

---

## 🎨 Make it yours (pick one)
1. Add a `<style>` block in `<head>` (ideas in `project-flask/static/style.css`).
2. A new page `/rules` with 3 guestbook rules, linked from home.
3. Show "🔥 Popular!" when there are more than 3 messages: `{% if messages|length > 3 %} … {% endif %}`.
4. ⭐ A 1–5 rating `<select name="rating">`, with ★ stars next to each message.

<details>
<summary><b>Show the full code at the end of the session</b>: <code>app.py</code></summary>

```python
from flask import Flask, redirect, render_template, request

app = Flask(__name__)
messages = []


@app.route("/")
def home():
    return render_template("index.html", messages=messages)


@app.route("/about")
def about():
    return "<h1>About</h1><p>Made at Buildathon 2</p><a href='/'>Home</a>"


@app.route("/hello/<name>")
def hello(name):
    return f"<h1>Hello, {name}! 👋</h1><a href='/'>Home</a>"


@app.route("/sign", methods=["POST"])
def sign():
    name = request.form.get("name", "").strip()
    message = request.form.get("message", "").strip()
    if name and message:
        messages.append({"name": name, "message": message})
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True, port=8000)
```

</details>

<details>
<summary><b>Show the full code at the end of the session</b>: <code>templates/index.html</code></summary>

```html
<!DOCTYPE html>
<html>
<head><title>Guestbook</title></head>
<body>
  <h1>📖 Buildathon Guestbook</h1>
  <p><a href="/about">About</a> · <a href="/hello/Buildathon">Say hello</a></p>

  <form action="/sign" method="post">
    <input name="name" placeholder="Your name" required>
    <textarea name="message" placeholder="Write something nice…" required></textarea>
    <button type="submit">Sign the guestbook</button>
  </form>

  <h2>Messages ({{ messages|length }})</h2>
  {% for m in messages|reverse %}
    <p><strong>{{ m.name }}</strong>: {{ m.message }}</p>
  {% else %}
    <p>No messages yet. Be the first!</p>
  {% endfor %}
</body>
</html>
```

</details>

---

## 🔴 Errors you might see

| You see | It means | Fix |
|---|---|---|
| `TemplateNotFound` | Flask can't find the HTML file | Folder named exactly `templates`, next to `app.py` |
| `405 Method Not Allowed` | The form POSTs, the route only takes GET | Add `methods=["POST"]` |
| `404 Not Found` | No route for that URL | Check the URL and the `@app.route` spelling |
| `NameError: request` | Not imported | Add it to `from flask import …` |
| `{{ x }}` shows on the page | You opened the .html file directly | Open http://127.0.0.1:8000 |
| Address already in use | An old server is still running | `Ctrl+C` it in the other terminal |

---

## 📤 Push your session

Stop the server (`Ctrl+C`). These commands work from any folder inside your repo:

```powershell
# Add, save and upload your session code
git add -A
git commit -m "Session 2: guestbook"
git push
```

**Practice ⭐ (optional, bonus points):** exercises F1–F3 in [03-PRACTICE.md](../03-PRACTICE.md), after this session if you have time, or after the Buildathon. They go in `practice/`, not in your session folder.
