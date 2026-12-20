# llm-json-clean

Strip `<think>...</think>` blocks (DeepSeek/Ollama reasoning) and extract valid JSON from LLM output. Built for workflows like n8n AI Agent + DeepSeek where think blocks break JSON parsing.

```bash
echo '<think>reasoning</think>{"ok":true}' | python3 llm_json_clean.py
```

Live demo: https://linhchicot.github.io/llm-json-clean/
More tools: [Linh Web](https://github.com/linhchicot/linh-web) · [Sentinel Agents](https://github.com/linhchicot/sentinel-agents) · [SiteWatch](https://chicotlinh.gumroad.com/l/tntxy)

MIT — Lính Chí Cốt

---

🐱 **Cat Dev** by Lính Chí Cốt · [Store](https://chicotlinh.gumroad.com/) · [GitHub](https://github.com/linhchicot)
