import json
from openai import OpenAI

from config import settings, SYSTEM_PROMPT
from tools import TOOLS_SCHEMA, execute_tool


class ResearchAgent:
    """Дослідницький агент з власним ReAct циклом."""

    def __init__(self):
        self.client = OpenAI(api_key=settings.openai_api_key.get_secret_value())
        self.model = settings.model_name

        self.messages = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]

    def chat(self, user_input: str) -> str:
        """Обробляє запит користувача через ReAct цикл."""

        self.messages.append({"role": "user", "content": user_input})


        for iteration in range(settings.max_iterations):


            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.messages,
                tools=TOOLS_SCHEMA,
                tool_choice="auto"  # LLM сам вирішує, чи викликати tool
            )

            message = response.choices[0].message

            if message.tool_calls:
                # Додаємо відповідь асистента в памʼять
                self.messages.append({
                    "role": "assistant",
                    "content": message.content,
                    "tool_calls": [
                        {
                            "id": tc.id,
                            "type": "function",
                            "function": {
                                "name": tc.function.name,
                                "arguments": tc.function.arguments
                            }
                        }
                        for tc in message.tool_calls
                    ]
                })


                for tool_call in message.tool_calls:
                    name = tool_call.function.name
                    arguments = json.loads(tool_call.function.arguments)


                    print(f"\n🔧 Tool call: {name}({self._format_args(arguments)})")


                    result = execute_tool(name, arguments)


                    preview = result[:200] + "..." if len(result) > 200 else result
                    print(f"📎 Result: {preview}")


                    self.messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": result
                    })

            else:

                final_response = message.content


                self.messages.append({
                    "role": "assistant",
                    "content": final_response
                })

                return final_response


        return "Досягнуто ліміт кроків. Спробуй уточнити запит."

    def _format_args(self, args: dict) -> str:
        """Форматує аргументи для логування."""
        parts = []
        for key, value in args.items():
            if isinstance(value, str) and len(value) > 50:
                value = value[:50] + "..."
            parts.append(f'{key}="{value}"')
        return ", ".join(parts)

    def clear_memory(self):
        """Очищає памʼять діалогу."""
        self.messages = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]
        print("🔄 Памʼять очищено.")
