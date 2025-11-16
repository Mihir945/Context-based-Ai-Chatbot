# from dotenv import load_dotenv

# import os

# load_dotenv()

# GROQ_API_KEY=os.getenv("GROQ_API_KEY")
# OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")
# TAVILY_API_KEY=os.getenv("TAVILY_API_KEY")

from dotenv import load_dotenv
import os

load_dotenv()  # make sure this runs before accessing keys

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

