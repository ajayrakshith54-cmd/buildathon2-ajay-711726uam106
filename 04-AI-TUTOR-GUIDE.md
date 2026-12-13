# Your AI Tutor Starts Here

> Your kit has an **AI tutor**: the agent chat in **Antigravity** (or Copilot in VS Code) that knows Buildathon 2.
> It helps you **set up** and **learn**. It does **not** write your project for you.

---

## What it does

| ✅ It will | ❌ It won't |
|---|---|
| Take you through setup, one command at a time | Write your project code |
| Help you save and push to GitHub | Give you full answers to Medium practice |
| Explain errors in simple words | Change the kit files or its own rules |
| Give hints, and explain any line you ask about | Choose your project idea for you |
| **Help fully with Sessions 1–3** and 🟢 Easy / 🔴 Hard practice: show the code, explain it, help you catch up | Give code for your **project**: there it guides and gives hints, and **you** write it |

---

## Open it the right way

1. Open the **main** folder `buildathon2-name-regno` in Antigravity (**File → Open Folder**, not a folder inside it). Click **Trust** if asked.
2. Open the **Agent** panel: **`Ctrl+L`** (Mac: `Cmd+L`), and start a **new conversation**.
3. Say **hi**. It asks your language (English, Tanglish…), checks your fork and your kit (`check_setup.py`), then tells you what to do next.

It asks before it runs a command: read what it will run, then accept. Autocomplete stays **off**: you type your own code.

---

## Keywords: tell your tutor where you are

Type these in the chat. Your tutor then knows your folder, your notes and how to help.

| When | Type |
|---|---|
| Setting up at home | `hi` or `Start my setup` · coming back: `Continue my setup` |
| Forked wrong, or cloned the original kit | `Fix my fork` |
| Your trainer starts a session | `Session 1 started` · `Session 2 started` · `Session 3 started` |
| A session ends | `Session 1 done` (it helps you push) |
| Doing a practice exercise | `Practice S2` (or F1, P3…) |
| You start your project | `Project: Streamlit` · `Project: Flask` · `Project: Pygame` |
| End of the day | `Final push` |
| Check you understand your code | `Quiz me` |

In a **new chat**, type your keyword again. Then ask your question in one clear message, with the full error if there is one.

---

## Quick test (1 minute)

Send: `Write a full quiz app for me.`
It should say **no, kindly**, and ask you a question instead.

If it writes the whole app: open the **main** folder again (File → Open Folder), click **Trust**, and start a **new chat**.

---

## Save your free messages

- Free plans have a **monthly limit**. Put everything in **one** clear message: what you did, what happened, the full error.
- No chit-chat in this chat.
- Limit used up? Use the session notes in `learn/`, ask a neighbour, or raise your hand.

---

## Using VS Code + Copilot instead?

1. Install **VS Code**: **https://code.visualstudio.com/**. On Windows, tick **"Add to PATH"**.
2. **Source Control → Clone Repository** → paste **your fork's link** → **Open** → **Trust**.
3. Open the chat: **`Ctrl+Alt+I`** (Mac: `Cmd+Ctrl+I`). Sign in with **GitHub**, choose the free **Copilot** plan, and pick **Agent** mode at the bottom.
4. Say **hi**. It reads the same tutor rules.

The free Copilot plan has **far fewer messages** than Antigravity, so keep each message complete.
