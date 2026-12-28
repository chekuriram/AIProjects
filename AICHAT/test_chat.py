"""
Test script to verify AI Chat functionality with Ollama and Qwen 3.5
"""

import ollama
from typing import List


def test_basic_chat():
    """Test basic chat functionality."""
    print("Testing basic chat functionality...")
    
    ai_chat = AIChat(model="qwen2.5:32b")
    
    # Test simple question
    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is 2 + 2?"}
    ]
    
    response = ai_chat.chat(messages, stream=False)
    
    print(f"Response: {response}")
    
    if "4" in response.lower():
        print("✓ Basic chat test PASSED")
        return True
    else:
        print("✗ Basic chat test FAILED")
        return False


def test_streaming_chat():
    """Test streaming chat functionality."""
    print("\nTesting streaming chat functionality...")
    
    ai_chat = AIChat(model="qwen2.5:32b")
    
    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain quantum computing briefly."}
    ]
    
    response = ai_chat.chat(messages, stream=True)
    
    if response is not None:
        print("✓ Streaming chat test PASSED")
        return True
    else:
        print("✗ Streaming chat test FAILED")
        return False


def test_model_info():
    """Test getting model information."""
    print("\nTesting model info retrieval...")
    
    ai_chat = AIChat(model="qwen2.5:32b")
    
    model_info = ai_chat.get_model_info()
    
    if 'error' not in model_info:
        print(f"✓ Model info test PASSED - Using model: {model_info['name']}")
        return True
    else:
        print(f"✗ Model info test FAILED - {model_info['error']}")
        return False


class AIChat:
    """AI Chat client using Ollama."""
    
    def __init__(self, model: str = "qwen2.5:32b", host: str = "http://localhost:11434"):
        self.model = model
        self.host = host
        
    def chat(self, messages: List[dict], stream: bool = True):
        try:
            response = ollama.chat(
                model=self.model,
                messages=messages,
                stream=stream
            )
            
            if stream:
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
    
    def generate(self, prompt: str, stream: bool = True):
        messages = [{"role": "user", "content": prompt}]
        return self.chat(messages, stream=stream)
    
    def get_model_info(self):
        try:
            import requests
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


if __name__ == "__main__":
    print("=" * 60)
    print("AI Chat Test Suite - Qwen 3.5 via Ollama")
    print("=" * 60)
    
    results = []
    
    # Run tests
    results.append(test_basic_chat())
    results.append(test_streaming_chat())
    results.append(test_model_info())
    
    # Summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    passed = sum(results)
    total = len(results)
    print(f"Passed: {passed}/{total}")
    
    if passed == total:
        print("\n✓ All tests PASSED!")
    else:
        print(f"\n✗ {total - passed} test(s) FAILED")
    
    print("=" * 60)
