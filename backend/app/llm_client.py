import os

# Check if MOCK_LLM is set to true in the .env file
MOCK = os.getenv("MOCK_LLM", "true").lower() == "true" 

def get_llm_response(text: str) -> str:
    """
    Mock LLM Client.
    In a real app, this would send 'text' (the masked PII text) to an LLM API.
    """
    if MOCK:
        # Returns a mocked response based on the masked input text
        return f"MOCK LLM RESPONSE: I have received your request. You said: [{text}]"
    
    # If you integrate a real LLM (like OpenAI or Gemini) it would go here
    return "Real LLM call not implemented (MOCK_LLM=false)."