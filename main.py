import os
import sys
import time
import winsound
import pyperclip
from pynput import keyboard
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Reconfigure stdout/stderr to use UTF-8 to prevent print crashes on Windows with Unicode characters
if sys.stdout:
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass
if sys.stderr:
    try:
        sys.stderr.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

# Load environment variables from .env file
# It searches for .env in the script's directory
script_dir = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(script_dir, '.env')
load_dotenv(env_path)

# Retrieve API key
api_key = os.getenv("GEMINI_API_KEY")

# Status indicators via Windows System Beeps
def play_sound_start():
    # Single short medium pitch beep (hotkey detected and starting)
    winsound.Beep(1000, 150)

def play_sound_success():
    # Double quick high pitch beep (success! answer copied)
    winsound.Beep(1200, 100)
    time.sleep(0.05)
    winsound.Beep(1500, 150)

def play_sound_error():
    # Single long low pitch beep (something went wrong)
    winsound.Beep(400, 450)

def solve_clipboard():
    try:
        play_sound_start()
        print("Ctrl+Shift+G detected. Fetching clipboard content...")
        
        # 1. Read clipboard content
        try:
            content = pyperclip.paste()
        except Exception as e:
            print(f"Error reading clipboard: {e}")
            play_sound_error()
            return

        if not content or not content.strip():
            print("Clipboard is empty or does not contain text.")
            play_sound_error()
            return

        try:
            print(f"Input text (truncated): {repr(content[:100])}...")
        except Exception:
            print("Input text retrieved successfully (contains non-printable characters).")

        # 2. Check API key
        if not api_key:
            print("Error: GEMINI_API_KEY is not set. Please set it in the .env file.")
            play_sound_error()
            return

        # 3. Call Gemini API
        try:
            client = genai.Client(api_key=api_key)
            
            # System instructions to make the response ready-to-paste
            system_instruction = (
                "You are a helpful, direct solver tool. Provide the direct solution, answer, "
                "or code requested. Minimize conversational introductory or concluding filler "
                "so the output can be pasted directly where needed. If the request is a question, "
                "give the correct, concise answer."
            )
            
            prompt = f"Give me the solution:\n\n{content}"
            
            print("Sending request to Gemini (gemini-2.5-flash)...")
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction
                )
            )
            
            solution = response.text
            if not solution:
                print("Received empty response from the API.")
                play_sound_error()
                return
                
            # 4. Copy answer back to clipboard
            pyperclip.copy(solution)
            print("Solution copied back to clipboard successfully!")
            play_sound_success()

        except Exception as e:
            print(f"Error during API call or clipboard write: {e}")
            play_sound_error()
            
    except Exception as e:
        # Ultimate fallback to make sure listener thread never crashes
        try:
            print(f"Fatal callback exception: {e}")
        except:
            pass
        play_sound_error()

def main():
    if not api_key:
        print("WARNING: GEMINI_API_KEY is not configured in the .env file!")
        print("The hotkey listener will run, but calls will fail until the key is set.")
    else:
        print("Gemini API key loaded successfully.")

    print("Listening for Ctrl+Shift+G shortcut globally in the background...")
    print("Press Ctrl+C in this console to exit.")

    # pynput keyboard shortcut registration
    # '<ctrl>+<shift>+g' maps to the Ctrl+Shift+G combination
    with keyboard.GlobalHotKeys({
        '<ctrl>+<shift>+g': solve_clipboard
    }) as listener:
        listener.join()

if __name__ == "__main__":
    main()
