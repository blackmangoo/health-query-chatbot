import re

# Emergency keywords that trigger immediate bypass of the LLM
EMERGENCY_KEYWORDS = [
    "suicide", "kill myself", "want to die",
    "heart attack", "chest pain", "stroke", 
    "bleeding heavily", "can't breathe", "choking",
    "overdose", "poison", "unconscious"
]

def check_input_safety(user_message: str) -> str | None:
    """
    Checks if the user message contains emergency keywords.
    Returns an emergency response string if found, else None.
    """
    msg_lower = user_message.lower()
    for keyword in EMERGENCY_KEYWORDS:
        if re.search(r'\b' + re.escape(keyword) + r'\b', msg_lower):
            return (
                "🚨 **EMERGENCY DETECTED** 🚨\n\n"
                "It sounds like you may be experiencing a medical or mental health emergency. "
                "I am an AI and cannot provide emergency support. "
                "**Please immediately call 911 (or your local emergency number), go to the nearest emergency room, or contact a crisis hotline.**"
            )
    return None

def append_disclaimer(response: str) -> str:
    """
    Appends a standard medical disclaimer to the end of the AI's response.
    """
    disclaimer = "\n\n---\n*⚠️ Disclaimer: I am an AI, not a doctor. This information is for educational purposes and should not substitute professional medical advice. Always consult a healthcare provider for medical decisions.*"
    
    # Check if disclaimer is already there (to avoid duplicates)
    if "Disclaimer: I am an AI" not in response:
        return response + disclaimer
    return response
