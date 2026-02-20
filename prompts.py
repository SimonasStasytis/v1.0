TONE_PRESETS = {
    "Formal": {
        "style": "Professional, concise, respectful. Avoid slang. Clear structure.",
        "extras": "Use complete sentences. Keep it crisp and business-appropriate.",
    },
    "Friendly": {
        "style": "Warm, helpful, approachable. Still clear and polite.",
        "extras": "Use a friendly greeting and a positive closing.",
    },
    "Short": {
        "style": "Very concise. Only the essentials. No fluff.",
        "extras": "Aim for ~60-90 words. One short paragraph if possible.",
    },
    "Customer Support": {
        "style": "Empathetic, solution-oriented, calm. Clear next steps.",
        "extras": "Acknowledge the issue briefly, propose steps, offer help.",
    },
    "Follow-up": {
        "style": "Polite, proactive, lightly assertive. Focus on next steps.",
        "extras": "Reference previous contact and propose concrete next action/time.",
    },
}

def build_prompt(
    recipient_name: str,
    sender_name: str,
    subject: str,
    context: str,
    goal: str,
    tone: str,
    extra_constraints: str = "",
) -> str:
    preset = TONE_PRESETS.get(tone, TONE_PRESETS["Formal"])

    recip = recipient_name if recipient_name else "there"
    sign = sender_name if sender_name else "Best regards"

    # System-style instructions (we'll embed as plain text for Ollama prompt)
    instructions = f"""
You are an assistant that writes high-quality email replies in English.
Return ONLY the final email text (no explanations, no markdown).
Tone requirements:
- Tone: {tone}
- Style: {preset["style"]}
- Extra: {preset["extras"]}

Hard rules:
- Do not invent facts not present in the context.
- If critical details are missing, ask 1-2 clarifying questions inside the email.
- Keep it clear and readable.
"""

    user_request = f"""
Subject: {subject}

Recipient name: {recip}

Context:
{context}

Goal for the reply:
{goal}

Optional constraints:
{extra_constraints if extra_constraints else "(none)"}

Write the email now. Include:
- Greeting (use recipient name if available)
- Body
- Closing + signature name if provided ({sender_name if sender_name else "no name provided"})
"""

    return instructions.strip() + "\n\n" + user_request.strip()