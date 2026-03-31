import os
from ddgs import DDGS
import trafilatura
import httpx

from config import settings

TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Пошук інформації в інтернеті через DuckDuckGo. Повертає заголовки, URL та короткі описи сторінок.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Пошуковий запит"
                    }
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "read_url",
            "description": "Читає та витягує основний текст з веб-сторінки за URL.",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "Повний URL сторінки (включаючи https://)"
                    }
                },
                "required": ["url"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "write_report",
            "description": "Зберігає Markdown-звіт у файл.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {
                        "type": "string",
                        "description": "Назва файлу (наприклад: report.md)"
                    },
                    "content": {
                        "type": "string",
                        "description": "Вміст звіту у форматі Markdown"
                    }
                },
                "required": ["filename", "content"]
            }
        }
    }
]




def web_search(query: str) -> str:
    """Пошук в DuckDuckGo."""
    try:
        results = DDGS().text(query, max_results=settings.max_search_results)

        if not results:
            return "Нічого не знайдено."

        output = []
        for i, r in enumerate(results, 1):
            output.append(f"{i}. {r.get('title', 'Без назви')}")
            output.append(f"   URL: {r.get('href', '')}")
            output.append(f"   {r.get('body', '')}\n")

        return "\n".join(output)

    except Exception as e:
        return f"Помилка пошуку: {e}"


def read_url(url: str) -> str:
    """Читає текст зі сторінки."""
    try:
        downloaded = trafilatura.fetch_url(url)

        if not downloaded:
            response = httpx.get(url, timeout=10, follow_redirects=True)
            downloaded = response.text

        text = trafilatura.extract(downloaded)

        if not text:
            return f"Не вдалося витягти текст з {url}"

        # Обрізаємо довгий текст
        if len(text) > settings.max_url_content_length:
            text = text[:settings.max_url_content_length] + "\n\n[...текст обрізано...]"

        return text

    except Exception as e:
        return f"Помилка читання {url}: {e}"


def write_report(filename: str, content: str) -> str:
    """Зберігає звіт у файл."""
    try:
        os.makedirs(settings.output_dir, exist_ok=True)

        if not filename.endswith(".md"):
            filename += ".md"

        filepath = os.path.join(settings.output_dir, filename)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

        return f"Звіт збережено: {filepath}"

    except Exception as e:
        return f"Помилка збереження: {e}"


def execute_tool(name: str, arguments: dict) -> str:
    """Виконує tool і повертає результат."""

    tools_map = {
        "web_search": web_search,
        "read_url": read_url,
        "write_report": write_report,
    }

    if name not in tools_map:
        return f"Невідомий інструмент: {name}"

    try:
        return tools_map[name](**arguments)
    except Exception as e:
        return f"Помилка виконання {name}: {e}"
