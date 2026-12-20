
import os
import httpx

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen3.5:2b")

API_URL = f"{OLLAMA_HOST}/api/chat"


def send_message(messages):
    payload = {
        "model": OLLAMA_MODEL,
        "messages": messages,
        "stream": False
    }

    try:
        response = httpx.post(
            API_URL,
            json=payload,
            timeout=300.0
        )

        response.raise_for_status()

        result = response.json()
        return result["message"]["content"]

    except httpx.HTTPStatusError as error:
        print(f"\nOllama returned an HTTP error: {error}")
    except httpx.RequestError as error:
        print(f"\nCould not connect to Ollama: {error}")
    except (KeyError, ValueError) as error:
        print(f"\nCould not process Ollama's response: {error}")

    return None


def main():
    print("=" * 50)
    print("             MySecAI - Lab 0")
    print("          Initial Setup - LLM Client")
    print("=" * 50)
    print(f" Ollama server: {OLLAMA_HOST}")
    print(f" Model:         {OLLAMA_MODEL}")
    print("\nType /exit to quit.\n")

    messages = []

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

        if not user_input:
            continue

        if user_input.lower() == "/exit":
            print("Goodbye!")
            break

        messages.append({
            "role": "user",
            "content": user_input
        })

        response = send_message(messages)

        if response is not None:
            messages.append({
                "role": "assistant",
                "content": response
            })

            print(f"\nAssistant: {response}\n")
        else:
            messages.pop()


if __name__ == "__main__":
    main()
