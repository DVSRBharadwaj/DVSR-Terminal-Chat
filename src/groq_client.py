from groq import Groq
from src.config import GROQ_API_KEY, MODEL, TEMPERATURE, MAX_TOKENS

client = Groq(api_key=GROQ_API_KEY)


def stream_response(messages):
    """
    Generator that yields tokens from Groq streaming response.
    Prints tokens live and returns the full text at the end.
    """
    print("\nDVSR: ", end="", flush=True)
    full_response = ""

    try:
        stream = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=TEMPERATURE,
            max_tokens=MAX_TOKENS,
            stream=True,
        )

        for chunk in stream:
            if chunk.choices[0].delta.content is not None:
                token = chunk.choices[0].delta.content
                print(token, end="", flush=True)
                full_response += token

        print()  # new line after complete response
        return full_response

    except Exception as e:
        print(f"\n[Groq Error] {str(e)}")
        return ""
