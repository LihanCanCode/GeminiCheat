# Gemini Clipboard Solver

A background utility that listens for `Ctrl + Shift + G` globally. When triggered, it grabs your copied text, sends it to the Gemini API with the request "Give me the solution", and copies the result back to your clipboard automatically.

## Features
- **Global Key Hook**: Works anywhere in Windows (browsers, text editors, IDEs).
- **Silent Background Run**: Runs in the background with no terminal windows visible.
- **Audio Feedback**:
  - **Single Beep**: Key pressed, request started.
  - **Double Beep (High)**: Request succeeded, response copied back to clipboard.
  - **Low Buzz**: Error occurred (empty clipboard, network issue, or API key missing).

---

## Installation & Setup

1. **Install Dependencies**:
   Install the required libraries by running:
   ```bash
   pip install -r requirements.txt
   ```

2. **Add Your API Key**:
   Create or edit the `.env` file in this directory and insert your Gemini API Key:
   ```env
   GEMINI_API_KEY=your_actual_api_key_here
   ```
   *(You can obtain an API key for free from [Google AI Studio](https://aistudio.google.com/))*

---

## Usage

### 1. Manual/Testing Mode (Visible Console)
Run this command in your terminal:
```bash
python main.py
```
This is useful for debugging as it prints errors and info to the console. You can press `Ctrl + C` in the console window to exit.

### 2. Silent Background Mode
Double-click `run_silent.vbs` to launch the script in the background. It will run silently without a command prompt window.

### 3. To Stop the Background Script
Open **Task Manager** (`Ctrl + Shift + Esc`), find `pythonw.exe` in the processes list, and click **End Task**.

---

## Run on Windows Startup (Optional)

If you want this utility to run automatically when you boot your PC:
1. Press `Win + R` to open the Run dialog.
2. Type `shell:startup` and press Enter. This opens the Windows Startup folder.
3. Right-click `run_silent.vbs` in this project folder, and click **Copy**.
4. Right-click inside the Windows Startup folder and click **Paste shortcut**.

Now, the clipboard solver will boot silently in the background every time you start Windows!
