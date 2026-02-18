# AI Jury Deliberation - Interactive HTML Version

This implementation allows you to watch the jury deliberation process step-by-step in a web browser.

## Setup

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Start the Flask server:
```bash
python server.py
```

The server will start on `http://localhost:5000`

2. Open the HTML file in your browser:
```bash
open index.html
```

Or simply double-click `index.html` to open it in your default browser.

## How It Works

The application follows the exact flow you requested:

1. **Initialization**: Calls `initialization(NUM_JURY_MEMBERS)` to set up the jury
   - Creates jury members with different AI models (OpenAI, Anthropic, Gemini)
   - Initializes memory and results

2. **Deliberation Rounds**: For each round, for each member:
   - Calls `run_single_jury(member, memory, round_index)`
   - Displays each jury member's contribution one at a time
   - Each member responds based on the conversation history

3. **Verdicts**: After all rounds complete:
   - Calls `get_verdicts(members, memory)` to get each member's vote
   - Displays individual verdicts (guilty/innocent)

4. **Final Verdict**: 
   - Calls `get_final_verdict(verdicts)` to calculate the final result
   - Displays the final verdict based on majority vote

## Features

- **Real-time Display**: Watch each jury member's response appear one by one
- **Beautiful UI**: Modern, gradient-based design with smooth animations
- **Configurable**: Choose the number of jurors (1-12) and rounds (1-10)
- **Color-coded Verdicts**: Guilty verdicts in red, innocent in green
- **Jury Info**: See all jury members and their personalities at the start

## API Endpoints

The Flask server provides these endpoints:

- `POST /api/initialize` - Initialize the jury session
- `POST /api/run_single` - Run a single jury member's deliberation
- `POST /api/get_verdicts` - Get verdicts from all jury members
- `POST /api/get_final_verdict` - Calculate and return the final verdict
- `POST /api/reset` - Reset the current session

## Notes

- Make sure the Flask server is running before opening the HTML file
- The HTML file makes API calls to `http://localhost:5000/api`
- Each deliberation round happens sequentially to show the natural flow of discussion
- The server stores session data in memory (resets when server restarts)
