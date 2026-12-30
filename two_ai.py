from google import genai

GEMINI_MODEL = "gemini-3.1-flash-lite"

gemini = genai.Client()           # reads GEMINI_API_KEY


def ask_gemini(prompt):
    return gemini.models.generate_content(model=GEMINI_MODEL, contents=prompt).text


mode = input("1 = study a topic, 2 = write code: ").strip()

if mode == "1":
    topic = input("Topic: ")
    answer = ask_gemini(f"Explain {topic} to a cybersecurity beginner in simple words.")
    request = "Check these notes for mistakes, then quiz me with 5 questions, one at a time."
elif mode == "2":
    task = input("What should the code do? ")
    answer = ask_gemini(f"Write beginner-friendly Python code to: {task}")
    request = f"Task: {task}\n\nReview this code and explain any fixes simply."
else:
    raise SystemExit("Please type 1 or 2.")

print("\n--- Gemini ---\n", answer)

with open("notes.txt", "w", encoding="utf-8") as file:
    file.write(request + "\n\n" + answer)

print("\nSaved to notes.txt. Copy all of it into the Claude app.")
