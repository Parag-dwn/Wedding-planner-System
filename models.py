from langchain.chat_models import init_chat_model
from dotenv import load_dotenv


load_dotenv()

gemini_model=init_chat_model("google_genai:gemini-3.6-flash")

