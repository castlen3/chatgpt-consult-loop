# ChatGPT Consult Loop

<p align="center">
  <b>A persistent ChatGPT consultation loop that helps lower-cost agents work with GPT-level review.</b>
</p>

<p align="center">
  <a href="README.md">繁體中文</a> · <b>English</b>
</p>

---

### What is this?

`chatgpt-consult-loop` is a workflow / skill for AI agents.

The idea is simple:

- Use AI agent software such as Hermes Agent, OpenCode, or OpenClaw as the **Worker Agent**, running a fast, low-cost model to do the actual work.
- Use ChatGPT Web as a **consultant / reviewer** only at key checkpoints.
- Keep all consultations inside the same ChatGPT conversation so the consultant remembers the task context.

This is not single-shot Q&A. It is a persistent consult loop within one task.

### When should I use it?

Use this when you want a low-cost model to handle a longer task, but you still want strong review at important moments.

Good fits include:

- Using DeepSeek, Qwen, MiMo, or another lower-cost model to write code, edit docs, and run tests.
- Asking ChatGPT to review the plan, diagnose failures, and validate completion.
- Saving premium model quota without giving up too much quality.
- Multi-step tasks that need occasional course correction.

### When should I not use it?

If the task is simple, just do it directly.

Avoid this workflow for:

- One-step tasks.
- Tasks that do not need outside review.
- Environments without Chrome, ChatGPT Web, or Chrome DevTools MCP.

### Core idea

```text
┌─────────────────────────────────────────────────┐
│                    Task Owner                    │
│                                                 │
│   ┌──────────────┐   consult loop   ┌─────────┐ │
│   │ Worker Agent │ ◄──────────────► │ ChatGPT │ │
│   │ low-cost LLM │                  │  Web    │ │
│   └──────┬───────┘                  └─────────┘ │
│          │                                      │
│          ▼                                      │
│       Executes the task                         │
└─────────────────────────────────────────────────┘
```

| Role | Suggested tool | Responsibility |
|---|---|---|
| Worker Agent | Agent software such as Hermes Agent, OpenCode, OpenClaw, Claude Code, or Codex CLI; model can be DeepSeek, Qwen, MiMo, or another low-cost model | Executes the task, edits files, runs tests, summarizes state |
| ChatGPT Web | ChatGPT Plus / Pro | Reviews plans, points out risks, diagnoses stuck states, validates completion |
| You | — | Task owner and final authority |

### What software can be the Worker Agent?

In this project, **Worker Agent** means the AI agent software that actually performs the task. It is not just the model itself.

Examples include:

- [Hermes Agent](https://github.com/NousResearch/hermes-agent)
- OpenCode
- OpenClaw
- Claude Code
- Codex CLI
- Any other agent that can read this workflow, edit files, run commands, and open ChatGPT Web through MCP / browser automation

In short:

- **Agent software** does the tool work, for example Hermes Agent / OpenCode / OpenClaw.
- **Underlying model** does the reasoning and text generation, for example DeepSeek / Qwen / MiMo.
- **ChatGPT Web** acts only as the consultant and reviewer at key checkpoints.

### Workflow

The Worker Agent returns to the same ChatGPT conversation at five key checkpoints:

1. **Bootstrap: before the task starts**
   - Set up ChatGPT as the persistent consultant.
   - Make it clear that this is a continuing task, not a one-off question.

2. **Plan Review: before execution**
   - The Worker shares its understanding and initial plan.
   - ChatGPT reviews the plan, finds risks, and suggests ordering changes.

3. **Stuck After Two Failures: after two failed attempts on the same subgoal**
   - The Worker stops instead of blindly retrying.
   - It shares both attempts, error messages, current state, and hypotheses with ChatGPT.

4. **Strategy Shift Review: when the task changes category or the next step is high-risk**
   - Do not wait for two failures if the problem category changed.
   - When the Worker notices the problem has shifted from the original task to a different category — for example, performance tuning turning into Windows deployment or process lifecycle issues — stop early and ask.
   - The goal is to prevent token burn and blind trial-and-error.

5. **Completion Review: before reporting back to the user**
   - The Worker asks ChatGPT to validate whether the task is actually complete.
   - The goal is to confirm that it basically works and has no blocking issues.

After receiving advice, the Worker should not follow it blindly. It should record:

```text
ChatGPT suggestion: ...
Worker adopts: ...
Worker rejects: ...
Reason: ...
Next step: ...
```

### Quick start: how do I use it the first time?

If this is your first time, follow this order:

1. **Open ChatGPT first**
   - Open `https://chatgpt.com/` in Chrome.
   - Make sure you are logged in and can send messages normally.

2. **Install this project as an agent skill**
   - Follow the "Install into Hermes Agent" commands below to copy `SKILL.md`, `templates/`, and `scripts/`.

3. **Load the skill inside your agent**
   - Type: `/skill chatgpt-consult-loop`

4. **Start a task by asking the agent to use the consult loop**
   - You can say:

```text
Use chatgpt-consult-loop to help me with this task:
[paste your task]
```

5. **The agent will consult ChatGPT at the checkpoints**
   - Task start: send `bootstrap` to establish the consultant role.
   - Before execution: send `plan_review` for plan review.
   - After two failed attempts: send `stuck_after_two_failures` for diagnosis.
   - Before completion: send `completion_review` for final validation.

6. **You remain the final authority**
   - ChatGPT is a consultant, not a command source.
   - The Worker Agent should explain why it adopts or rejects suggestions.

### Prerequisites

You need:

1. Chrome opened and logged in to `chatgpt.com`.
2. An AI agent that supports MCP. [Hermes Agent](https://github.com/NousResearch/hermes-agent) is recommended.
3. Chrome DevTools MCP connected.
4. For Chrome 149+, make sure remote debugging is enabled at `chrome://inspect/#remote-debugging`.

### Chrome DevTools MCP setup

This project **does not bundle Chrome DevTools MCP**. The MCP server is usually part of the user's agent environment, so the skill keeps it as an external prerequisite instead of vendoring it.

The simplest way to run it is with `npx`:

```bash
npx -y chrome-devtools-mcp@latest --autoConnect --no-usage-statistics
```

If you use Hermes Agent, you can add it as an MCP server:

```bash
hermes mcp add chrome-devtools \
  --command "npx -y chrome-devtools-mcp@latest --autoConnect --no-usage-statistics"

hermes mcp test chrome-devtools
```

If your Hermes version asks for the command interactively, paste this command when prompted:

```text
npx -y chrome-devtools-mcp@latest --autoConnect --no-usage-statistics
```

For Chrome 149+, open:

```text
chrome://inspect/#remote-debugging
```

Then make sure remote debugging is enabled.

### Install into Hermes Agent

```bash
# 1. Enter the project directory
cd chatgpt-consult-loop

# 2. Create the Hermes skill directory
mkdir -p ~/.hermes/skills/chatgpt-consult-loop

# 3. Copy the skill, templates, and scripts
cp -R SKILL.md templates scripts ~/.hermes/skills/chatgpt-consult-loop/
```

### Usage

Load the skill inside your agent:

```text
/skill chatgpt-consult-loop
```

When a task needs a second opinion, the Worker Agent follows the flow defined in:

- `templates/bootstrap.md`
- `templates/plan_review.md`
- `templates/stuck_after_two_failures.md`
- `templates/strategy_shift_review.md`
- `templates/completion_review.md`

### Fill templates with Python

```python
from scripts.consult_loop import fill_template, save_round

prompt = fill_template(
    "plan_review",
    **{
        "原始任務描述": "Improve the README",
        "Worker 的理解": "Make the project easier for beginners to understand and install",
        "步驟列表": "1. Inspect current files\n2. Rewrite README\n3. Run tests",
        "限制條件": "Do not leak private information",
        "風險項目": "Over-editing may make the message less focused",
    },
)

path = save_round("plan_review", prompt, "ChatGPT response")
print(path)
```

To check for unfilled `{{placeholder}}` values:

```python
from scripts.consult_loop import find_placeholders

missing = find_placeholders(prompt)
print(missing)
```

You can also use strict mode to fail when placeholders remain:

```python
prompt = fill_template("plan_review", strict=True, **fields)
```

### Project structure

```text
chatgpt-consult-loop/
├── README.md              # Traditional Chinese documentation
├── README.en.md           # English documentation
├── SKILL.md
├── LICENSE
├── .gitignore
├── scripts/
│   └── consult_loop.py
├── templates/
│   ├── bootstrap.md
│   ├── plan_review.md
│   ├── stuck_after_two_failures.md
│   ├── strategy_shift_review.md
│   └── completion_review.md
├── tests/
│   └── test_consult_loop.py
└── logs/
    └── .gitkeep
```

### Tests

The test suite uses Python's built-in `unittest`, so no extra dependency is required:

```bash
python3 -m unittest discover -s tests -v
```

### Known limitations

| Limitation | Notes |
|---|---|
| Requires Chrome and ChatGPT Web | A browser session must be available and logged in. |
| Requires MCP automation | If Chrome DevTools MCP is not connected, the agent cannot automate ChatGPT Web. |
| ChatGPT frontend can change | Selectors or editor behavior may break after a website update. |
| Long conversations can exceed context | For long tasks, ask ChatGPT to summarize decisions periodically. |
| One task should stay in one conversation | Opening a new conversation loses the consultant's prior context. |

### License

MIT
