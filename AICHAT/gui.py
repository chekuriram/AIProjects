"""
GUI Chat Application using Ollama and Qwen 3.5 Model
This application provides a graphical user interface for the AI chat.
"""

import tkinter as tk
from tkinter import ttk, scrolledtext
import ollama
import requests
from typing import List


class AIGUI:
    """Graphical User Interface for AI Chat."""
    
    def __init__(self):
        """Initialize the GUI application."""
        self.root = tk.Tk()
        self.root.title("AI Chat with Qwen 3.5")
        self.root.geometry("800x600")
        
        # Initialize AI chat client
        self.ai_chat = None
        
        # Model selection variable (instance attribute for access in other methods)
        self.model_var = tk.StringVar(value="qwen2.5:32b")
        
        # Setup UI components
        self.setup_ui()
        
        # Check Ollama connection
        self.check_ollama_connection()
    
    def setup_ui(self):
        """Setup the user interface components."""
        # Main container with padding
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0)
        
        # Title
        title_label = ttk.Label(
            main_frame, 
            text="AI Chat with Ollama and Qwen 3.5",
            font=('Arial', 16, 'bold')
        )
        title_label.grid(row=0, column=0, pady=(0, 20))
        
        # Status bar
        self.status_var = tk.StringVar(value="Connecting to Ollama...")
        status_bar = ttk.Label(
            main_frame,
            textvariable=self.status_var,
            relief=tk.SUNKEN,
            padding=[5, 5]
        )
        status_bar.grid(row=1, column=0, sticky='ew')
        
        # Chat container with scrollable text
        chat_container = ttk.Frame(main_frame)
        chat_container.grid(row=2, column=0, pady=(0, 10))
        
        # Create scrollbar
        scrollbar = ttk.Scrollbar(chat_container, orient=tk.VERTICAL)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Chat text area with scroll
        self.chat_text = scrolledtext.ScrolledText(
            chat_container,
            wrap=tk.WORD,
            font=('Courier', 12),
            padx=10,
            pady=10
        )
        self.chat_text.pack(fill=tk.BOTH, expand=True)
        
        # Input frame
        input_frame = ttk.Frame(main_frame)
        input_frame.grid(row=3, column=0, sticky=(tk.W, tk.E))
        
        # Model selection dropdown (using self.model_var)
        model_combo = ttk.Combobox(
            input_frame,
            textvariable=self.model_var,
            values=["qwen3.5:4b", "qwen3.8:27b"],
            width=20
        )
        model_combo.grid(row=0, column=0, padx=(0, 10))
        
        # Send button
        self.send_btn = ttk.Button(
            input_frame,
            text="Send Message",
            command=self.send_message
        )
        self.send_btn.grid(row=0, column=1, padx=(0, 10))
        
        # Clear button
        self.clear_btn = ttk.Button(
            input_frame,
            text="Clear Chat",
            command=self.clear_chat
        )
        self.clear_btn.grid(row=0, column=2)
        
        # Info label
        info_label = ttk.Label(
            main_frame,
            text="Powered by Qwen 3.5 via Ollama",
            font=('Arial', 9),
            foreground='gray'
        )
        info_label.grid(row=4, column=0, sticky=(tk.W, tk.E))
    
    def check_ollama_connection(self):
        """Check if Ollama is running and available."""
        try:
            response = requests.get("http://localhost:11434/api/tags", timeout=5)
            models = response.json().get('models', [])
            
            if not models:
                self.status_var.set("Warning: No models found. Pull 'qwen2.5:32b' first.")
                return
            
            # Find the selected model
            selected_model = self.model_var.get()
            model_found = False
            for model in models:
                if model.get('name') == selected_model:
                    self.status_var.set(f"Connected to Ollama. Using {selected_model}")
                    model_info = model.get('size', '0 MB')
                    self.status_var.set(f"Connected to Ollama. Model size: {model_info}")
                    model_found = True
                    break
            
            if not model_found:
                self.status_var.set(f"Warning: Model '{selected_model}' not found. Please pull it first.")
                
        except Exception as e:
            self.status_var.set(f"Error: {str(e)}. Please ensure Ollama is running.")
    
    def send_message(self):
        """Send a message to the AI."""
        try:
            # Get user input
            user_input = self.chat_text.get(1.0, tk.END).strip()
            
            if not user_input or user_input.lower() in ['quit', 'exit']:
                return
            
            # Clear input
            self.chat_text.delete(1.0, tk.END)
            
            # Display user message
            self.chat_text.insert(tk.END, f"User: {user_input}\n")
            self.chat_text.insert(tk.END, "AI: ")
            self.chat_text.config(state=tk.DISABLED)
            
            # Send to AI
            messages = [{"role": "user", "content": user_input}]
            response = self.ai_chat.chat(messages, stream=False)
            
            if response:
                self.chat_text.insert(tk.END, f"AI: {response}\n")
            else:
                self.chat_text.insert(tk.END, "AI: Sorry, I encountered an error.\n")
            
            self.chat_text.config(state=tk.NORMAL)
            
        except Exception as e:
            self.chat_text.insert(tk.END, f"Error: {str(e)}\n")
            self.chat_text.config(state=tk.NORMAL)
    
    def clear_chat(self):
        """Clear the chat history."""
        self.chat_text.delete(1.0, tk.END)
        self.chat_text.insert(tk.END, "Chat cleared.\n")


def main():
    """Main function to run the GUI application."""
    app = AIGUI()
    app.root.mainloop()


if __name__ == "__main__":
    main()
