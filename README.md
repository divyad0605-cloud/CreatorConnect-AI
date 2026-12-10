# 🚀 CreatorConnect AI

## Intelligent Creator & Brand Partnership Assistant

CreatorConnect AI is an AI-powered application designed to simplify influencer marketing, creator discovery, personalized outreach, and brand partnership management.

## Features

- **Dashboard:** View creator, campaign, and email statistics.
- **Creator Discovery:** Explore creators from a local database.
- **AI Email Generator:** Generate personalized brand collaboration emails using Google Gemini.
- **Reply Classification:** Analyze and classify creator responses using AI.
- **Campaign Management:** Create and store marketing campaigns.
- **Email History:** Retrieve previously generated emails.
- **AI Recommendations:** Discover suitable creators based on brand requirements, niche, budget, and target audience.

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- SQLite
- Pandas
- Python-dotenv

## Project Structure

    CreatorConnect-AI/
    ├── app.py
    ├── ai_service.py
    ├── database.py
    ├── requirements.txt
    ├── README.md
    └── .gitignore

## Installation and Setup

### 1. Create a virtual environment

    python -m venv .venv

### 2. Activate the virtual environment (Windows)

    .venv\Scripts\activate

### 3. Install dependencies

    pip install -r requirements.txt

### 4. Configure the Gemini API key

Create a .env file in the project folder and add:

    GEMINI_API_KEY=your_api_key_here

### 5. Run the application

    streamlit run app.py

## Security

- API keys are stored in environment variables.
- Sensitive files are excluded using .gitignore.
- Application records are stored locally using SQLite.

## Limitations

- Creator recommendations use the available local creator dataset.
- AI-generated recommendations and pricing estimates require human verification.
- AI features depend on Gemini API availability.
- Generated emails are not automatically sent.

## Learning Outcomes

- AI API integration
- Prompt engineering
- Python application development
- Database management
- Interactive dashboard development
- Error handling
- Secure API key management

## Conclusion

CreatorConnect AI demonstrates how generative AI can support influencer marketing workflows by combining intelligent recommendations, personalized communication, and campaign management in a single application.

Developed as an internship project.