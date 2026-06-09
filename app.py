# import os 
# import gradio as gr
# from google import genai
# from google.genai import types
# from dotenv import load_dotenv

# # Load environment variables from .env
# load_dotenv()
# api_key = os.getenv("GEMINI_API_KEY")
# if not api_key:
#     raise ValueError("GEMINI_API_KEY not found in .env file.")

# # Initialize the modern Gemini Client
# client = genai.Client(api_key=api_key)

# def chat_with_gemini(message, history):
#     """
#     message: current user message (string)
#     history: list of dicts in standard format {"role": "user"/"assistant", "content": "..."}
#     """
#     # 1. Convert Gradio's standard history format to google.genai Content types
#     formatted_history = []
#     for turn in history:
#         formatted_history.append(
#             types.Content(
#                 role=turn["role"],
#                 parts=[types.Part.from_text(text=turn["content"])]
#             )
#         )
    
#     try:
#         # 2. Re-create the chat session state with existing history
#         chat = client.chats.create(
#             model="gemini-2.5-flash",
#             history=formatted_history
#         )
        
#         # 3. Send the newest message and get the response
#         response = chat.send_message(message)
#         return response.text
        
#     except Exception as e:
#         return f"Error from Gemini APIs: {e}"

# # Build the cleaner, bug-free Gradio Interface
# demo = gr.ChatInterface(
#     fn=chat_with_gemini,
#     type="messages",  # Dict format mapping: {"role": "user", "content": "..."}
#     title="Gemini 2.5 Flash Chatbot",
#     description="A sleek chatbot powered by the latest google-genai SDK.",
# )

# # Run the app 
# if __name__ == "__main__":
#     demo.launch(share=True)

import os 
import gradio as gr
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file.")

# Initialize the modern Gemini Client
client = genai.Client(api_key=api_key)

def chat_with_gemini(message, history):
    """
    message: current user message (string)
    history: list of lists in older format [[user, assistant], [user, assistant]]
    """
    # Convert older Gradio history format to google.genai Content types
    formatted_history = []
    for user_turn, assistant_turn in history:
        formatted_history.append(
            types.Content(role="user", parts=[types.Part.from_text(text=user_turn)])
        )
        formatted_history.append(
            types.Content(role="model", parts=[types.Part.from_text(text=assistant_turn)])
        )
    
    try:
        # Re-create the chat session state with existing history
        chat = client.chats.create(
            model="gemini-2.5-flash",
            history=formatted_history
        )
        
        # Send the newest message and get the response
        response = chat.send_message(message)
        return response.text
        
    except Exception as e:
        return f"Error from Gemini APIs: {e}"

# Build the older-compatible Gradio Interface (type="messages" removed)
demo = gr.ChatInterface(
    fn=chat_with_gemini,
    title="Gemini 2.5 Flash Chatbot",
    description="A sleek chatbot powered by the latest google-genai SDK.",
)

# Run the app 
if __name__ == "__main__":
    demo.launch(share=True)