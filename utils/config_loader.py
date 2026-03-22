import json
import os

def load_config():

    config = {}

    # Try environment first (deployment)
    api_key = os.getenv("GROQ_API_KEY")

    if api_key:
        config["GROQ_API_KEY"] = api_key
    else:
        # fallback to local config
        with open("config.json", "r") as file:
            config = json.load(file)

    return config