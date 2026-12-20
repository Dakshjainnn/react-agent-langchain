# ReAct Agent (LangChain + Gemini)

A ReAct-style agent built with LangChain that reasons step by step and calls a web search tool to answer questions it cannot answer from the model alone.

## How it works

The [ReAct](https://arxiv.org/abs/2210.03629) pattern interleaves **reasoning** and **acting**: the model thinks about what it needs, invokes a tool, observes the result, and repeats until it can answer.

| Piece | Choice |
|---|---|
| LLM | Google Gemini 1.5 Flash (`langchain-google-genai`) |
| Tool | Tavily web search (`langchain-tavily`) |
| Prompt | `hwchase17/react` from LangChain Hub |
| Tracing | LangSmith (optional) |

`verbose=True` on the executor prints the full thought/action/observation trace.

## Setup

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in your keys:

```bash
cp .env.example .env
```

```
LANGCHAIN_API_KEY=your_langsmith_api_key_here
GOOGLE_API_KEY=your_google_ai_studio_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

- **Google AI Studio** — [aistudio.google.com](https://aistudio.google.com/app/apikey)
- **Tavily** — [tavily.com](https://tavily.com)
- **LangSmith** (optional tracing) — [smith.langchain.com](https://smith.langchain.com)

## Running it

```bash
python agent.py
```

Edit the `input` in the `agent_executor.invoke(...)` call to ask something else.

## Note

Keys are loaded from `.env`, which is gitignored. Never commit real credentials.
