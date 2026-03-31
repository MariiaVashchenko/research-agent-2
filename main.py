from agent import ResearchAgent


def main():
    print("=" * 50)
    print("🔍 Research Agent")
    print("=" * 50)
    print("Команди:")
    print("  exit — вийти")
    print("  new  — очистити памʼять")
    print("=" * 50)
    print()

    # Створюємо агента
    try:
        agent = ResearchAgent()
        print("✅ Агент готовий!\n")
    except Exception as e:
        print(f"❌ Помилка: {e}")
        return

    # Головний цикл
    while True:
        try:
            user_input = input("You: ").strip()

            if not user_input:
                continue

            if user_input.lower() in ["exit", "quit", "вихід"]:
                print("👋 Бувай!")
                break

            if user_input.lower() in ["new", "нова", "clear"]:
                agent.clear_memory()
                continue

            print()
            response = agent.chat(user_input)
            print(f"\nAgent: {response}\n")

        except KeyboardInterrupt:
            print("\n👋 Бувай!")
            break
        except Exception as e:
            print(f"❌ Помилка: {e}\n")


if __name__ == "__main__":
    main()