from typing import List, Dict, Generator
from src.config import client, MODEL_NAME, TEMPERATURE, MAX_TOKENS
from src.prompts import MEDICAL_ASSISTANT_PROMPT
from src.safety import check_input_safety, append_disclaimer

def get_initial_messages() -> List[Dict[str, str]]:
    """Returns the initial message list with the system prompt."""
    return [
        {"role": "system", "content": MEDICAL_ASSISTANT_PROMPT}
    ]

def get_chat_response(messages: List[Dict[str, str]]) -> Generator[str, None, None]:
    """
    Sends the message history to the Groq API and yields the streamed response chunks.
    Also handles safety checks on the latest user message.
    """
    # 1. Input Safety Check on the latest user message
    latest_user_msg = ""
    for msg in reversed(messages):
        if msg["role"] == "user":
            latest_user_msg = msg["content"]
            break
            
    safety_block = check_input_safety(latest_user_msg)
    if safety_block:
        # If it's an emergency, yield the safety block and stop
        yield safety_block
        return

    # 2. Call Groq API with streaming
    try:
        completion = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            temperature=TEMPERATURE,
            max_tokens=MAX_TOKENS,
            stream=True
        )
        
        full_response = ""
        for chunk in completion:
            content = chunk.choices[0].delta.content
            if content:
                full_response += content
                yield content
                
    except Exception as e:
        yield f"❌ **API Error:** {str(e)}\n\nPlease try again later."
