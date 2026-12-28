"""
AI Chat Application using Ollama and Qwen 3.5 Model
This application provides an interactive chat interface powered by the Qwen 3.5 model via Ollama.
"""

import ollama
import requests
from typing import List, Optional
from datetime import datetime
import json


class AIChat:
    """AI Chat client using Ollama and Qwen 3.5 model."""
    
    def __init__(self, model: str = "qwen3.8:27b", host: str = "http://localhost:11434"):
        """
        Initialize the AI Chat client.
        
        Args:
            model: The Ollama model to use (default: qwen3.8:27b - available in your instance)
            host: The Ollama server address (default: localhost:11434)
        """
        self.model = model
        self.host = host
        
    def chat(self, messages: List[dict], stream: bool = True) -> Optional[str]:
        """
        Send a message to the AI and receive a response.
        
        Args:
            messages: List of message objects with 'role' and 'content' keys
            stream: Whether to stream the response (default: True)
            
        Returns:
            The AI's response as a string, or None if an error occurs
        """
        try:
            response = ollama.chat(
                model=self.model,
                messages=messages,
                stream=stream
            )
            
            if stream:
                # For streaming, we need to collect the response
                full_response = ""
                for chunk in response:
                    content = chunk.get('message', {}).get('content', '')
                    full_response += content
                
                return full_response
            else:
                return response['message']['content']
                
        except Exception as e:
            print(f"Error during chat: {e}")
            return None
    
    def generate(self, prompt: str, stream: bool = True) -> Optional[str]:
        """
        Generate text based on a prompt.
        
        Args:
            prompt: The input prompt for generation
            stream: Whether to stream the response (default: True)
            
        Returns:
            The generated text as a string, or None if an error occurs
        """
        messages = [{"role": "user", "content": prompt}]
        return self.chat(messages, stream=stream)
    
    def get_model_info(self) -> dict:
        """
        Get information about the configured model.
        
        Returns:
            Dictionary containing model information
        """
        try:
            response = requests.get(f"{self.host}/api/tags")
            models = response.json().get('models', [])
            
            for model in models:
                if model.get('name') == self.model:
                    return {
                        'name': model.get('name'),
                        'size': model.get('size'),
                        'digest': model.get('digest'),
                        'modified_at': model.get('modified_at')
                    }
            return {'error': 'Model not found'}
        except Exception as e:
            return {'error': str(e)}


class ChatInterface:
    """Interactive chat interface for the AI Chat application."""
    
    def __init__(self, ai_chat: AIChat):
        """
        Initialize the chat interface.
        
        Args:
            ai_chat: The AIChat instance to use
        """
        self.ai_chat = ai_chat
        self.messages: List[dict] = [
            {"role": "system", "content": "You are a helpful AI assistant powered by Qwen 3.5."}
        ]
    
    def clear_history(self):
        """Clear the conversation history."""
        self.messages = [{"role": "system", "content": "You are a helpful AI assistant powered by Qwen 3.5."}]
    
    def add_message(self, role: str, content: str):
        """
        Add a message to the conversation history.
        
        Args:
            role: The role of the sender ('user' or 'assistant')
            content: The message content
        """
        self.messages.append({"role": role, "content": content})
    
    def get_response(self, user_message: str, stream: bool = True) -> str:
        """
        Get a response from the AI for a user message.
        
        Args:
            user_message: The user's message
            stream: Whether to stream the response (default: True)
            
        Returns:
            The AI's response as a string
        """
        self.add_message("user", user_message)
        response = self.ai_chat.chat(self.messages, stream=stream)
        
        if response:
            self.add_message("assistant", response)
            return response
        else:
            return "Sorry, I encountered an error. Please check your connection and try again."
    
    def print_history(self):
        """Print the current conversation history."""
        print("\n--- Conversation History ---")
        for msg in self.messages:
            role = msg['role'].capitalize()
            content = msg['content']
            print(f"\n{role}: {content}")
        print("--- End of History ---\n")


def main():
    """Main function to run the AI Chat application."""
    
    # Initialize the AI chat client with Qwen 3.8 model (available in your instance)
    ai_chat = AIChat(model="qwen3.8:27b")
    
    # Create the interactive chat interface
    chat_interface = ChatInterface(ai_chat)
    
    print("=" * 60)
    print("AI Chat with Ollama and Qwen 3.5 Model")
    print("=" * 60)
    print("\nThis chat is powered by the Qwen 3.5 model via Ollama.")
    print("Type 'quit' or 'exit' to close the application.\n")
    
    # Check if Ollama is running
    try:
        response = requests.get(f"{ai_chat.host}/api/tags")
        models = response.json().get('models', [])
        
        if not models:
            print("Warning: No models found. Please start Ollama first.")
            print("Run 'ollama serve' to start the Ollama server.\n")
        else:
            print(f"Available models: {[m['name'] for m in models]}")
    except Exception as e:
        print(f"Warning: Could not connect to Ollama. {e}")
        print("Please ensure Ollama is running on http://localhost:11434\n")
    
    # Get model info
    model_info = ai_chat.get_model_info()
    if 'error' not in model_info:
        print(f"Using model: {model_info['name']}")
    
    # Interactive chat loop
    while True:
        try:
            user_input = input("\nYou: ").strip()
            
            if user_input.lower() in ['quit', 'exit']:
                print("\nGoodbye!")
                break
            
            if not user_input:
                continue
            
            print("\nAI: ", end="")
            response = chat_interface.get_response(user_input)
            print(response)
            
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break


if __name__ == "__main__":
    main()
