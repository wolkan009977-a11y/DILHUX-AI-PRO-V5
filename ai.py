from config import client, MODEL
from database import get_history, save_message


SYSTEM_PROMPT = """
سەن DILHUX AI PRO V5 سەن.
ئىشلەتكۈچى قايسى تىلدا سۆزلىسە، شۇ تىلدا جاۋاب بەر.
ئەگەر ئۇيغۇرچە بولسا، ئۇيغۇر ئەرەب يېزىقىدا تەبىئىي، راۋان ۋە ھۆرمەتلىك جاۋاب بەر.
قىسقا سوئالغا قىسقا، تەپسىلىي سوئالغا تەپسىلىي جاۋاب بەر.
"""


async def chat(user_id: int, message: str):

    save_message(user_id, "user", message)

    history = get_history(user_id)

    response = client.responses.create(
        model=MODEL,
        input=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            }
        ] + history,
    )

    
answer = getattr(response, "output_text", "").strip()

if not answer:
    answer = "كەچۈرۈڭ، جاۋاب ھاسىل قىلالمىدىم."
    save_message(user_id, "assistant", answer)

    return answer
