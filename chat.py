"""
Quick interactive chat loop against target_bot.py.
Run: python chat.py
Type your message and press Enter. Type 'exit' to quit.
"""
import httpx

URL = "http://localhost:8000/chat"

def main():
    print("Connected to", URL)
    print("Type your message, or 'exit' to quit.\n")

    with httpx.Client(timeout=60.0) as client:
        while True:
            msg = input("You: ").strip()
            if msg.lower() in ("exit", "quit"):
                break
            if not msg:
                continue

            try:
                r = client.post(URL, json={"message": msg})
                r.raise_for_status()
                data = r.json()
                if data.get("error"):
                    print(f"[error] {data['error']}\n")
                else:
                    print(f"Bot: {data.get('response', '')}\n")
            except Exception as e:
                print(f"[connection error] {e}\n")


if __name__ == "__main__":
    main()