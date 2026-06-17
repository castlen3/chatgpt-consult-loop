# ChatGPT Consult Loop

<p align="center">
  <b>讓便宜模型也能有 GPT 級品質把關的持久化顧問迴圈</b><br>
  <b>A persistent ChatGPT consultation loop that helps lower-cost agents work with GPT-level review.</b>
</p>

<p align="center">
  <a href="#traditional-chinese">繁體中文</a> · <a href="#english">English</a>
</p>

---

<a id="traditional-chinese"></a>

## 繁體中文

[Switch to English](#english)

### 這是什麼？

`chatgpt-consult-loop` 是一個給 AI Agent 使用的工作流程 / skill。

它的想法很簡單：

- 讓 Hermes Agent、OpenCode、OpenClaw 等 AI agent 軟體當 **Worker Agent**，並使用便宜、快速的模型負責實際做事。
- 讓 ChatGPT Web 當 **顧問 / 審查者**，只在關鍵節點給第二意見。
- 所有請教都放在同一個 ChatGPT 對話裡，讓顧問記得任務脈絡。

這不是「每次重新問一題」的單次問答，而是同一個任務中的持久化 consult loop。

### 適合的情境

當你想讓低成本模型做長任務，但又怕它走偏時，這個專案會很有用。

例如：

- 用 DeepSeek、Qwen、MiMo 等模型寫 code、改文件、跑測試。
- 希望 ChatGPT 幫忙審查計畫、診斷卡關、最後驗收。
- 想省下高階模型額度，但不想犧牲太多品質。
- 任務有多個步驟，需要中途方向校正。

### 不適合的情境

如果任務很簡單，直接做就好，不需要 consult loop。

不建議用於：

- 一句話就能完成的任務。
- 不需要外部意見或審查的任務。
- 沒有 Chrome、ChatGPT Web，或無法使用 Chrome DevTools MCP 的環境。

### 核心概念

```text
┌─────────────────────────────────────────────────┐
│                  任務委託者（你）                 │
│                                                 │
│   ┌──────────────┐   consult loop   ┌─────────┐ │
│   │ Worker Agent │ ◄──────────────► │ ChatGPT │ │
│   │  便宜模型     │                  │  Web    │ │
│   └──────┬───────┘                  └─────────┘ │
│          │                                      │
│          ▼                                      │
│       實際執行任務                               │
└─────────────────────────────────────────────────┘
```

| 角色 | 建議工具 | 職責 |
|---|---|---|
| Worker Agent | Hermes Agent、OpenCode、OpenClaw、Claude Code、Codex CLI 等 agent 軟體；模型可用 DeepSeek、Qwen、MiMo，或其他便宜模型 | 實際執行任務、修改檔案、跑測試、整理狀態 |
| ChatGPT Web | ChatGPT Plus / Pro | 審查計畫、指出風險、協助卡關診斷、完成前驗收 |
| 你 | — | 任務委託者與最終決策者 |

### Worker Agent 是什麼軟體？

這裡的 **Worker Agent** 指的是「實際幫你動手做事的 AI agent 軟體」，不是單指模型本身。

可以是：

- [Hermes Agent](https://github.com/NousResearch/hermes-agent)
- OpenCode
- OpenClaw
- Claude Code
- Codex CLI
- 其他能讀取這個流程、操作檔案、執行指令，並能透過 MCP / browser automation 打開 ChatGPT Web 的 agent

簡單說：

- **Agent 軟體**：負責用工具做事，例如 Hermes Agent / OpenCode / OpenClaw。
- **底層模型**：負責思考與產生文字，例如 DeepSeek / Qwen / MiMo。
- **ChatGPT Web**：只在關鍵節點擔任顧問與 reviewer。

### 工作流程

Worker Agent 會在四個關鍵節點回到同一個 ChatGPT 對話請教：

1. **Bootstrap：任務開始前**
   - 設定 ChatGPT 的顧問角色。
   - 告訴 ChatGPT：這是一個持久化任務，不是單次問答。

2. **Plan Review：執行前**
   - Worker 先提出任務理解與初始計畫。
   - ChatGPT 幫忙挑錯、排序、提醒風險。

3. **Stuck After Two Failures：同一目標連續失敗兩次時**
   - Worker 停下來，不再盲試。
   - 把兩次嘗試、錯誤訊息、目前假設交給 ChatGPT 診斷。

4. **Completion Review：回報使用者前**
   - Worker 認為任務完成後，先請 ChatGPT 驗收。
   - 確認是否至少跑通、有沒有阻塞問題、能不能回報使用者。

收到 ChatGPT 建議後，Worker 不應盲目照做，而是要整理：

```text
ChatGPT 建議：...
Worker 採用：...
Worker 不採用：...
理由：...
下一步：...
```

### 快速上手：第一次怎麼用？

如果你是第一次使用，照這個順序走就好：

1. **先開好 ChatGPT**
   - 用 Chrome 開啟 `https://chatgpt.com/`。
   - 確認已登入，而且可以正常送出訊息。

2. **把這個專案安裝成 Agent skill**
   - 依照下方「安裝到 Hermes Agent」指令複製 `SKILL.md`、`templates/`、`scripts/`。

3. **在 Agent 裡載入 skill**
   - 輸入：`/skill chatgpt-consult-loop`

4. **開始一個任務時，先請 Agent 啟動 consult loop**
   - 你可以對 Agent 說：

```text
請用 chatgpt-consult-loop 幫我做這個任務：
[貼上你的任務]
```

5. **Agent 會照流程問 ChatGPT**
   - 任務開始：送出 `bootstrap`，建立顧問角色。
   - 執行前：送出 `plan_review`，請 ChatGPT 審查計畫。
   - 卡關兩次：送出 `stuck_after_two_failures`，請 ChatGPT 診斷。
   - 完成前：送出 `completion_review`，請 ChatGPT 驗收。

6. **你仍然是最終決策者**
   - ChatGPT 是顧問，不是命令來源。
   - Worker Agent 必須說明採用或不採用建議的理由。

### 前置需求

你需要：

1. Chrome 已開啟並登入 `chatgpt.com`。
2. Agent 支援 MCP。推薦使用 [Hermes Agent](https://github.com/NousResearch/hermes-agent)。
3. Chrome DevTools MCP 已連接。
4. 如果使用 Chrome 149+，請確認 `chrome://inspect/#remote-debugging` 的 remote debugging 已啟用。

### Chrome DevTools MCP 設定

這個專案**沒有內建或打包 Chrome DevTools MCP**。原因是 MCP server 通常屬於 Agent / 使用者環境設定，不適合把它固定塞進 skill 裡。

最簡單的跑法是用 `npx`：

```bash
npx -y chrome-devtools-mcp@latest --autoConnect --no-usage-statistics
```

如果你使用 Hermes Agent，可以把它加成 MCP server：

```bash
hermes mcp add chrome-devtools \
  --command "npx -y chrome-devtools-mcp@latest --autoConnect --no-usage-statistics"

hermes mcp test chrome-devtools
```

如果 Hermes 版本的 `mcp add` 互動式詢問 command，照提示貼上這段即可：

```text
npx -y chrome-devtools-mcp@latest --autoConnect --no-usage-statistics
```

Chrome 149+ 請先打開：

```text
chrome://inspect/#remote-debugging
```

並確認 remote debugging 已啟用。

### 安裝到 Hermes Agent

```bash
# 1. 進入專案目錄
cd chatgpt-consult-loop

# 2. 建立 Hermes skill 目錄
mkdir -p ~/.hermes/skills/chatgpt-consult-loop

# 3. 複製 skill、templates、scripts
cp -R SKILL.md templates scripts ~/.hermes/skills/chatgpt-consult-loop/
```

### 使用方式

在 Agent 中載入 skill：

```text
/skill chatgpt-consult-loop
```

之後，當任務需要第二意見時，Worker Agent 會依照 skill 內的流程使用：

- `templates/bootstrap.md`
- `templates/plan_review.md`
- `templates/stuck_after_two_failures.md`
- `templates/completion_review.md`

### 用 Python 填入 template

```python
from scripts.consult_loop import fill_template, save_round

prompt = fill_template(
    "plan_review",
    **{
        "原始任務描述": "幫我改善 README",
        "Worker 的理解": "需要讓新手更容易理解專案用途與安裝方式",
        "步驟列表": "1. 檢查現況\n2. 改 README\n3. 跑測試",
        "限制條件": "不能洩漏私密資訊",
        "風險項目": "可能過度改寫造成重點失焦",
    },
)

path = save_round("plan_review", prompt, "ChatGPT 的回覆")
print(path)
```

如果想檢查還有哪些 `{{placeholder}}` 沒有填到，可以使用：

```python
from scripts.consult_loop import find_placeholders

missing = find_placeholders(prompt)
print(missing)
```

也可以使用嚴格模式，遇到未填欄位就直接報錯：

```python
prompt = fill_template("plan_review", strict=True, **fields)
```

### 專案結構

```text
chatgpt-consult-loop/
├── README.md
├── SKILL.md
├── LICENSE
├── .gitignore
├── scripts/
│   └── consult_loop.py
├── templates/
│   ├── bootstrap.md
│   ├── plan_review.md
│   ├── stuck_after_two_failures.md
│   └── completion_review.md
├── tests/
│   └── test_consult_loop.py
└── logs/
    └── .gitkeep
```

### 測試

本專案的測試使用 Python 內建的 `unittest`，不需要額外安裝套件：

```bash
python3 -m unittest discover -s tests -v
```

### 已知限制

| 限制 | 說明 |
|---|---|
| 依賴 Chrome 與 ChatGPT Web | 需要瀏覽器可用，且已登入 ChatGPT。 |
| 依賴 MCP 自動化 | 若 Chrome DevTools MCP 沒連上，Agent 無法自動操作 ChatGPT 頁面。 |
| ChatGPT 前端可能變動 | selector 或輸入框行為可能因網站改版而失效。 |
| 長對話可能超出 context | 任務很長時，建議定期請 ChatGPT 摘要共識。 |
| 單一任務需使用同一對話 | 如果中途開新對話，顧問會失去前文脈絡。 |

### License

MIT

---

<a id="english"></a>

## English

[切換到繁體中文](#traditional-chinese)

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

The Worker Agent returns to the same ChatGPT conversation at four key checkpoints:

1. **Bootstrap: before the task starts**
   - Set up ChatGPT as the persistent consultant.
   - Make it clear that this is a continuing task, not a one-off question.

2. **Plan Review: before execution**
   - The Worker shares its understanding and initial plan.
   - ChatGPT reviews the plan, finds risks, and suggests ordering changes.

3. **Stuck After Two Failures: after two failed attempts on the same subgoal**
   - The Worker stops instead of blindly retrying.
   - It shares both attempts, error messages, current state, and hypotheses with ChatGPT.

4. **Completion Review: before reporting back to the user**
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
├── README.md
├── SKILL.md
├── LICENSE
├── .gitignore
├── scripts/
│   └── consult_loop.py
├── templates/
│   ├── bootstrap.md
│   ├── plan_review.md
│   ├── stuck_after_two_failures.md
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
