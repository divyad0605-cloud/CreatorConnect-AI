import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_email(creator_name, brand_name, product, tone):
    prompt = f"""
    Write a personalized brand collaboration email.

    Creator: {creator_name}
    Brand: {brand_name}
    Product: {product}
    Tone: {tone}

    Include:
    - Email subject
    - Personalized greeting
    - Brand introduction
    - Collaboration proposal
    - Call to action
    - Professional closing

    Keep the email under 200 words.
    Do not invent facts about the creator.
    """

    response = client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=prompt
    )

    return response.text

def classify_reply(reply):
    prompt = f"""
    Classify the following creator reply into
    one of these categories:

    - Interested
    - Not Interested
    - Negotiation
    - Needs Information
    - Follow-up Required

    Creator reply:
    {reply}

    Return only the category name.
    """

    response = client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=prompt
    )

    return response.text.strip()
if __name__ == "__main__":
    email = generate_email(
        "Emma Wilson",
        "FitLife",
        "Fitness Clothing",
        "Professional and friendly"
    )

    print(email)
def recommend_creators(brand, niche, budget, audience, creators):
    prompt = f"""
    Act as an influencer marketing specialist.

    Brand: {brand}
    Target niche: {niche}
    Campaign budget: ${budget}
    Target audience: {audience}

    Available creators:
    {creators}

    Recommend up to 3 suitable creators.
    Only recommend creators from the provided list.

    For each creator, explain:
    - Creator name
    - Why they are a good match
    - Suggested collaboration strategy
    - Budget suitability

    Clearly mention if any information is missing.
    """

    response = client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=prompt
    )

    return response.text