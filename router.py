from intent import classify
from medical import medical_response
from search import search
import requests

# Use the OpenAI-compatible chat endpoint, not raw /completion.
# Raw /completion sends your prompt as plain text with no chat
# template applied, so Phi-4-mini-instruct doesn't reliably know
# where the prompt ends and its answer should begin. That's what
# was causing it to ramble into fake "Explanation:" sections and
# invented follow-up Q&A. /v1/chat/completions applies the model's
# built-in chat template automatically (llama-server reads this
# from the GGUF's embedded metadata).
LLAMA_URL = "http://127.0.0.1:8080/v1/chat/completions"

SYSTEM_PROMPT = (
    "You are the official AI assistant of CPR Hospital Kolhapur. "
    "Answer ONLY using the Hospital Information given to you. "
    "Never invent doctor names, timings, phone numbers, or facts "
    "not present in the Hospital Information. "
    "Reply in ONE short sentence and nothing else - "
    "no headings, no 'Explanation', no follow-up questions, "
    "no restating the question, no extra commentary."
)


def hospital_response(question):

    context = search(question)

    if context.strip() == "":
        # No relevant info found in the knowledge base at all.
        return None

    payload = {
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"Hospital Information:\n{context}\n\nQuestion: {question}"
            }
        ],
        "temperature": 0,
        "top_p": 0.8,
        "repeat_penalty": 1.2,
        "max_tokens": 60,
        "stop": [
            "\n\n",
            "Explanation",
            "Question:",
            "Question 2",
            "Q:"
        ]
    }

    try:

        response = requests.post(
            LLAMA_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        data = response.json()

        answer = (
            data.get("choices", [{}])[0]
            .get("message", {})
            .get("content", "")
            .strip()
        )

        if answer:
            return answer

        # LLM responded but gave nothing usable - fall back to the
        # raw matched knowledge instead of a dead-end message.
        return context.strip()

    except Exception as e:

        # IMPORTANT: previously this returned a generic error string,
        # which get_reply() treated as a valid answer and never
        # fell back to anything better. If the local LLM server
        # (llama.cpp at 127.0.0.1:8080) is down, slow, or crashes,
        # the user should still get the matched hospital info
        # instead of "Sorry, I couldn't generate a reply." every time.
        print("LLM call failed, falling back to raw context. Error:", e)
        return context.strip()


def get_reply(question):

    intent = classify(question)

    # Greeting
    if intent == "greeting":

        return "Hello! Welcome to CPR Hospital Kolhapur. How can I assist you today?"

    # Hospital Questions
    if intent == "hospital":

        answer = hospital_response(question)

        if answer:
            return answer

        # fallback to medical
        return medical_response(question)

    # Medical Questions
    if intent == "medical":

        return medical_response(question)

    # Unknown
    return (
        "Sorry, I can only answer questions related to "
        "CPR Hospital and general healthcare information."
    )


if __name__ == "__main__":

    while True:

        q = input("Question : ")

        if q.lower() == "exit":
            break

        print()
        print(get_reply(q))
        print("-" * 70)
