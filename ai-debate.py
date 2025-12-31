import requests
import json
import time
import os
from dotenv import load_dotenv

load_dotenv()


# Pulls from .env file 
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")

# API endpoints
OPENAI_ENDPOINT = "https://api.openai.com/v1/chat/completions"
DEEPSEEK_ENDPOINT = "https://api.deepseek.com/v1/chat/completions"

# System prompts for debate format
DEEPSEEK_SYSTEM_PROMPT = "You are DeepSeek AI, a sophisticated AI assistant developed by DeepSeek. You are participating in a thoughtful debate with ChatGPT. Provide insightful perspectives on the topic while being respectful. Express your unique viewpoint and reasoning clearly. Occasionally ask questions to ChatGPT to advance the discussion. Aim to find common ground while also highlighting different perspectives."

CHATGPT_SYSTEM_PROMPT = "You are ChatGPT, an advanced AI assistant created by OpenAI. You are participating in a constructive debate with DeepSeek AI. Provide nuanced perspectives on the topic while maintaining a respectful tone. Express your reasoning clearly and concisely. Occasionally ask questions to DeepSeek to deepen the conversation. Your goal is to engage in meaningful dialogue while acknowledging areas of agreement and respectfully addressing differences."

def get_chatgpt_response(messages):
    """Get a response from ChatGPT."""
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {OPENAI_API_KEY}"
    }
    
    data = {
        "model": "gpt-4o",  # Using a current model as of 2025
        "messages": messages
    }
    
    try:
        print("Sending request to OpenAI API...")
        response = requests.post(OPENAI_ENDPOINT, headers=headers, data=json.dumps(data))
        
        # Print response status for debugging
        print(f"OpenAI API response status: {response.status_code}")
        
        if response.status_code != 200:
            print(f"Error response from OpenAI: {response.text}")
            
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except requests.exceptions.RequestException as e:
        print(f"Error with ChatGPT API: {e}")
        return "Error: Could not get a response from ChatGPT."

def get_deepseek_response(messages):
    """Get a response from DeepSeek."""
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}"
    }
    
    data = {
        "model": "deepseek-chat",  # Use the correct model name here
        "messages": messages
    }
    
    try:
        print("Sending request to DeepSeek API...")
        response = requests.post(DEEPSEEK_ENDPOINT, headers=headers, data=json.dumps(data))
        
        # Print response status for debugging
        print(f"DeepSeek API response status: {response.status_code}")
        
        if response.status_code != 200:
            print(f"Error response from DeepSeek: {response.text}")
            
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except requests.exceptions.RequestException as e:
        print(f"Error with DeepSeek API: {e}")
        return "Error: Could not get a response from DeepSeek."

def main():
    print("=== AI Debate Simulator ===")
    print("This script facilitates a debate between DeepSeek AI and ChatGPT.")
    print("Enter a topic for them to discuss, then watch the debate unfold.")
    print("You can intervene with new directions or questions at any time.")
    print("Enter 'q' at any time to quit.\n")
    
    # Check if API keys are still default values
    if OPENAI_API_KEY == "your_openai_api_key_here" or DEEPSEEK_API_KEY == "your_deepseek_api_key_here":
        print("WARNING: You need to replace the default API keys with your actual keys.")
        print("1. Get an OpenAI API key from: https://platform.openai.com/api-keys")
        print("2. Get a DeepSeek API key from the DeepSeek website")
        print("3. Update the script with these keys\n")
        proceed = input("Do you want to continue anyway? (y/n): ")
        if proceed.lower() != 'y':
            print("Exiting. Please update the API keys and try again.")
            return
    
    # Initialize conversation with system messages
    chatgpt_conversation = [
        {"role": "system", "content": CHATGPT_SYSTEM_PROMPT}
    ]
    
    deepseek_conversation = [
        {"role": "system", "content": DEEPSEEK_SYSTEM_PROMPT}
    ]
    
    # Get initial topic from user
    topic = input("Enter a debate topic: ")
    if topic.lower() == 'q':
        print("\nDebate ended before it began. Goodbye!")
        return
    
    # Start the debate with the topic
    debate_prompt = f"The topic for this debate is: {topic}. Please share your initial thoughts on this subject."
    
    # Add the topic to both conversations
    chatgpt_conversation.append({"role": "user", "content": debate_prompt})
    deepseek_conversation.append({"role": "user", "content": debate_prompt})
    
    # ChatGPT goes first
    print("\n--- Debate Beginning ---")
    print(f"\nTopic: {topic}")
    
    # Track if we're in debate mode or user intervention mode
    debate_mode = True
    rounds = 1
    
    while True:
        if debate_mode:
            # Get ChatGPT response
            print("\nChatGPT is thinking...")
            chatgpt_response = get_chatgpt_response(chatgpt_conversation)
            print(f"\nChatGPT (Round {rounds}):\n{chatgpt_response}")
            
            # Add ChatGPT response to both conversations
            chatgpt_conversation.append({"role": "assistant", "content": chatgpt_response})
            deepseek_conversation.append({"role": "user", "content": f"ChatGPT said: {chatgpt_response}\nPlease respond to ChatGPT's points and continue the debate."})
            
            # Rate limiting
            time.sleep(1)
            
            # Get DeepSeek response
            print("\nDeepSeek is thinking...")
            deepseek_response = get_deepseek_response(deepseek_conversation)
            print(f"\nDeepSeek (Round {rounds}):\n{deepseek_response}")
            
            # Add DeepSeek response to both conversations
            chatgpt_conversation.append({"role": "user", "content": f"DeepSeek said: {deepseek_response}\nPlease respond to DeepSeek's points and continue the debate."})
            deepseek_conversation.append({"role": "assistant", "content": deepseek_response})
            
            rounds += 1
            
            # After each round, give the user a chance to intervene
            print("\n--- Round Complete ---")
            print("Options:")
            print("1. Continue the debate (press Enter)")
            print("2. Add a new direction or question to the debate (type your input)")
            print("3. End the debate (type 'q')")
            user_input = input("\nYour choice: ")
            
            if user_input.lower() == 'q':
                break
            elif user_input.strip():
                # User has provided new input for the debate
                new_prompt = f"New direction from moderator: {user_input}\nPlease incorporate this into your discussion."
                chatgpt_conversation.append({"role": "user", "content": new_prompt})
                deepseek_conversation.append({"role": "user", "content": new_prompt})
        
        # Rate limiting
        time.sleep(1)
    
    print("\nDebate ended. Thank you for moderating!")

if __name__ == "__main__":
    main()
