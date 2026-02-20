import os
import sys
from datetime import datetime

from src.config import SYSTEM_PROMPT, END_PHRASES, HISTORY_FILE
from src.groq_client import stream_response


def clear_screen():
    """Clear terminal screen (cross-platform)"""
    os.system("cls" if os.name == "nt" else "clear")


def load_history():
    """Load previous chat messages from HISTORY_FILE if exists."""
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    if not os.path.exists(HISTORY_FILE):
        return messages

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            current_role = None
            current_content = []

            for line in f:
                line = line.rstrip("\n")
                if not line.strip():
                    continue

                if line.startswith("USER:"):
                    if current_role and current_content:
                        messages.append(
                            {
                                "role": current_role,
                                "content": "\n".join(current_content).strip(),
                            }
                        )
                    current_role = "user"
                    current_content = [line[5:].strip()]
                elif line.startswith("DVSR:"):
                    if current_role and current_content:
                        messages.append(
                            {
                                "role": current_role,
                                "content": "\n".join(current_content).strip(),
                            }
                        )
                    current_role = "assistant"
                    current_content = [line[5:].strip()]
                else:
                    if current_content:
                        current_content.append(line)

            if current_role and current_content:
                messages.append(
                    {
                        "role": current_role,
                        "content": "\n".join(current_content).strip(),
                    }
                )

    except Exception as e:
        print(f"[Warning] Could not load history: {e}")

    return messages


def save_message(role: str, content: str):
    """Append one message to history file with timestamp"""
    if not content:
        return

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    prefix = "USER:" if role == "user" else "DVSR:"

    with open(HISTORY_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {prefix} {content}\n")
        f.write("\n")


def run_chatbot():
    """Main loop: welcome → activate → chat until end"""
    clear_screen()
    print("═══════════════════════════════════════════════")
    print("       DVSR ChatBot  (Groq + Llama 3.3)      ")
    print("═══════════════════════════════════════════════")
    print()
    print("  Commands:")
    print("    activate     → start chatting")
    print("    end / quit / bye / exit   → finish")
    print()
    print("  Tip: say 'explain in detail' for longer answers")
    print("  Tip: ask for tables — e.g. 'comparison table of LLM vs RAG'")
    print("═══════════════════════════════════════════════\n")

    messages = load_history()
    active = False

    while True:
        try:
            user_input = input("> ").strip()

            if not user_input:
                continue

            if not active:
                if user_input.lower() == "activate":
                    active = True
                    clear_screen()
                    print("Chat activated. Ask anything.\n")
                    continue
                else:
                    print("Type 'activate' to begin.\n")
                    continue

            # ── Active chat ─────────────────────────────────────────────
            if user_input.lower() in END_PHRASES:
                print("\nGoodbye! 👋")
                break

            save_message("user", user_input)
            messages.append({"role": "user", "content": user_input})

            assistant_reply = stream_response(messages)

            # ── Handle assistant reply ──────────────────────────────────
            if assistant_reply:
                # No table rendering anymore — just print cleanly
                print(assistant_reply)

                # Save raw reply to history
                save_message("assistant", assistant_reply)
                messages.append({"role": "assistant", "content": assistant_reply})

        except KeyboardInterrupt:
            print("\n\nInterrupted. Goodbye.")
            break
        except Exception as e:
            print(f"\n[Error] {str(e)}")
            continue


if __name__ == "__main__":
    run_chatbot()
