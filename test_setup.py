import sys
print(f"Python version: {sys.version}")

try:
    import langchain
    print("✓ LangChain installed")
except ImportError:
    print("✗ LangChain not installed")

try:
    import ollama
    print("✓ Ollama installed")
except ImportError:
    print("✗ Ollama not installed")

try:
    from langchain_community.llms import Ollama
    print("✓ LangChain Community (Ollama support) installed")
except ImportError:
    print("✗ LangChain Community not installed")

try:
    import pandas
    print("✓ Pandas installed")
except ImportError:
    print("✗ Pandas not installed")

try:
    import numpy
    print("✓ Numpy installed")
except ImportError:
    print("✗ Numpy not installed")

try:
    from dotenv import load_dotenv
    print("✓ Python-dotenv installed")
except ImportError:
    print("✗ Python-dotenv not installed")

print("\n✅ Setup complete!")
