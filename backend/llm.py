# backend/llm.py
# backend/llm.py
import os
from dotenv import load_dotenv
import json
from typing import Dict

# Load .env file
load_dotenv()  # automatically reads .env in the same folder

class MockLLM:
    """Mock LLM for development and testing"""
    def __init__(self):
        self.responses: Dict[str, str] = {
            "greet": "Hello! How can I assist you with booking an interview slot today?",
            "view slots": "Here are the available interview slots. Please let me know which one you'd prefer.",
            "book slot": "I've successfully booked your interview slot. Looking forward to meeting you!",
            "end": "Thank you for using our interview booking system. Have a great day!"
        }
    
    def generate(self, prompt: str, max_tokens: int = 100) -> str:
        # Simple pattern matching for mock responses
        if "greet" in prompt.lower():
            return self.responses["greet"]
        elif "view" in prompt.lower() and "slot" in prompt.lower():
            return self.responses["view slots"]
        elif "book" in prompt.lower():
            return self.responses["book slot"]
        elif "end" in prompt.lower():
            return self.responses["end"]
        return "I understand. How else can I help you?"

class LLM:
    def __init__(self):
        # Using MockLLM for development to avoid API quota issues
        self.llm = MockLLM()
        
    def generate(self, prompt: str, max_tokens: int = 100):
        """
        Generate text using the mock LLM implementation
        """
        return self.llm.generate(prompt, max_tokens)