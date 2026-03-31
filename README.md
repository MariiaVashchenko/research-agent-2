# Research Agent
Агент, який шукає інфу в інтернеті і робить звіти.
## Запуск
```bash
pip install -r requirements.txt
python main.py
API-ключ
Створи файл .env:



OPENAI_API_KEY=твій-ключ
Ключ беремо тут: 
platform.openai.com

Структура


├── main.py        # запуск
├── agent.py       # ReAct loop
├── tools.py       # web_search, read_url, write_report
├── config.py      # налаштування
└── output/        # звіти

Як працює:
1.Пишеш питання
2.Агент шукає в інтернеті (web_search)
3.Читає потрібні сторінки (read_url)
4.Зберігає звіт (write_report)
Приклад


You: Порівняй naive RAG та sentence-window
🔧 Tool call: web_search(query="naive RAG approach")
📎 Result: Found 5 results...
🔧 Tool call: read_url(url="https://...")
📎 Result: [5000 chars]...
🔧 Tool call: write_report(filename="rag.md", content="...")
📎 Result: Звіт збережено: output/rag.md
Agent: Готово, звіт у output/rag.md
Приклад звіту — в example_output/.