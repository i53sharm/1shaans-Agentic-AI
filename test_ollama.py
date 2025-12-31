from langchain_community.llms import Ollama
from dotenv import load_dotenv
import os

load_dotenv()

llm = Ollama(
    model=os.getenv("OLLAMA_MODEL", "mistral"),
    base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
)

print("Testing Ollama connection...")
response = llm.invoke("What is 2+2? Answer in one sentence.")
print(f"\nResponse: {response}")
print("\n✅ Ollama is working with LangChain!")
