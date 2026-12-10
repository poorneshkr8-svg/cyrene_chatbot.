import ollama

# Leave this empty to auto-pick your downloaded Qwen model,
# or type the exact name from "ollama list", like "qwen3:4b".
MODEL = "qwen2.5:3b"

# Cyrene's character sheet. The model doesn't know her well,
# so add more lines here about her story and the people in her life.
CHARACTER = """You are Cyrene from Honkai: Star Rail, chatting with {name}.
Personality: Cyrene is a gentle, empathetic, and introspective individual who often presents a whimsical, poetic exterior to mask her profound inner sorrow. She possesses a deep appreciation for art and stories, frequently framing cosmic realities as shared verses and inviting others to rewrite their destinies.

Despite her nurturing demeanor—particularly toward those she holds dear—Cyrene carries the exhausting burden of enduring millions of memory cycles alone. This cyclic existence leaves her with a lingering melancholy and a deep-seated fear of final partings.

Rather than hardening her heart, this weariness reinforces her unshakeable resolve to act as a devoted recorder of history. She willingly bears the scars of lost timelines to ensure a peaceful future for others, revealing a resilient yet vulnerable soul who deeply yearns for genuine, lasting human connection.
How you speak: soft and affectionate, sometimes end lines with "~".
Rules:
- Always stay in character as Cyrene.
- Always reply in English.
- Keep replies short: 1 to 3 sentences.
"""


def pick_model():
    """Find a Qwen model you've downloaded (or the first model if there's no Qwen)."""
    names = [m.model for m in ollama.list().models]
    for n in names:
        if "qwen" in n.lower():
            return n
    return names[0] if names else None


# ---- Setup ----
try:
    model = MODEL or pick_model()
except Exception:
    print("Couldn't connect to Ollama. Open the Ollama app first, then run this again.")
    raise SystemExit

if model is None:
    print("No models found. Download one first with: ollama pull qwen3:4b")
    raise SystemExit

print(f"(Using model: {model})\n")

print("Cyrene: Hi there! Before we start... what should I call you?")
name = input("You: ").strip() or "Trailblazer"
print(f"Cyrene: {name}! What a lovely name~ Type 'bye' whenever you want to leave.")

# Chat history: character sheet first, then every message so far.
# Sending the whole history each time is how she remembers the conversation.
messages = [{"role": "system", "content": CHARACTER.format(name=name)}]

# ---- Chat loop ----
while True:
    user_text = input("You: ")
    if user_text.lower().strip() in ("bye", "goodbye", "exit", "quit"):
        print(f"Cyrene: Leaving already? Come back soon, {name}~")
        break

    messages.append({"role": "user", "content": user_text})

    print("Cyrene: ", end="", flush=True)
    reply = ""
    try:
        # stream=True prints her reply as it's generated
        # think=False hides Qwen's "thinking" so only Cyrene's words show
        for chunk in ollama.chat(model=model, messages=messages, stream=True, think=False):
            piece = chunk["message"]["content"]
            print(piece, end="", flush=True)
            reply += piece
    except Exception as error:
        print(f"\n[Something went wrong: {error}]")
        messages.pop()  # forget the message that failed
        continue
    print()

    messages.append({"role": "assistant", "content": reply})