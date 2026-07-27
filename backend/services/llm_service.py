import os
import json

from groq import Groq



client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)



def generate_answer(
    question,
    context
):


    prompt = f"""

You are VidRAG, an AI assistant for YouTube videos.

Answer the user's question using ONLY the given video context.


Return ONLY valid JSON.

No markdown.
No explanation outside JSON.


JSON format:

{{
    "answer": "",
    "timestamp": "",
    "explanation": "",
    "additional_information": ""
}}



Rules:

- Answer should be short and direct.
- Timestamp must be in MM:SS - MM:SS format.
- Timestamp should come from the context timestamps.
- Explanation should explain the video content.
- Additional information can contain useful related knowledge.
- If answer is not available:
  "I don't know based on this video."


Video Context:

{context}



Question:

{question}

"""


    response = client.chat.completions.create(

        model="llama-3.1-8b-instant",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.2,

        response_format={
            "type": "json_object"
        }

    )


    result = response.choices[0].message.content


    return json.loads(result)