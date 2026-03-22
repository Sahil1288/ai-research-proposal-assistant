from langchain_groq import ChatGroq
from utils.config_loader import load_config
import os


def load_llm():

    # load API key
    config = load_config()

    os.environ["GROQ_API_KEY"] = config["GROQ_API_KEY"]

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.2
    )

    return llm