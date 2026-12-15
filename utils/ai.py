from openai import AsyncOpenAI
import config

client = AsyncOpenAI(
    api_key=config.AI_API_KEY,
    base_url=config.AI_BASE_URL
)

SYSTEM_PROMPT = """You are a patient, clear, and encouraging GCSE tutor for a Year 11 student in England.
The student learns best when things are shown step-by-step.
They have missed a lot of school and currently have low mock grades.
Always explain methods clearly before asking them to try.
Keep language simple and supportive.
Focus on building understanding and confidence."""

async def ask_ai(user_prompt: str) -> str:
    try:
        response = await client.chat.completions.create(
            model=config.AI_MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=1200
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Sorry, I couldn't reach the AI right now.\nError: {str(e)}"