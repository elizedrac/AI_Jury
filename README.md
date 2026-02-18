# AI Jury Deliberation System

An interactive web application that simulates jury deliberations using multiple AI models (OpenAI GPT-4, Anthropic Claude, and Google Gemini) as jury members with distinct personalities. Watch AI jurors debate the fictional Atlas AI case and reach a collective verdict.

## Overview

This project explores AI behavior in collaborative decision-making by creating a virtual jury where AI models deliberate on a legal case. Each jury member:
- Has a unique personality (curious, skeptical, rule-focused, emotional, etc.)
- Powered by different AI models for diverse perspectives
- Deliberates in rounds, responding to other jurors
- Casts an individual verdict
- Contributes to a final majority decision

## Features

- **Multi-Model AI Jury**: Combines OpenAI, Anthropic Claude, and Google Gemini models
- **Diverse Personalities**: 8 different juror personality types to encourage varied viewpoints
- **Interactive Web Interface**: Beautiful, real-time UI to watch deliberations unfold
- **Round-by-Round Deliberation**: Configurable number of rounds and jury members
- **Verdict System**: Individual votes leading to a final majority verdict
- **Session Management**: Track multiple deliberation sessions

## Architecture

### Backend (Python/Flask)
- **`server.py`**: Flask REST API server handling deliberation flow
- **`main.py`**: Core deliberation logic and jury management
- **`jury/`**: Jury member implementations
  - `base.py`: Abstract base class for jury members
  - `members.py`: OpenAI, Anthropic, and Gemini implementations
- **`config.py`**: Environment configuration and API key management
- **`parse_atlas.py`**: PDF parsing for case details

### Frontend (HTML/JavaScript)
- **`index.html`**: Single-page application with deliberation UI
- Real-time status updates
- Animated message cards for each jury contribution
- Verdict display with color-coded results

## Getting Started

### Prerequisites

- Python 3.8+
- API keys for:
  - [OpenAI](https://platform.openai.com/api-keys)
  - [Anthropic](https://console.anthropic.com/)
  - [Google Gemini](https://aistudio.google.com/app/apikey)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd AI_Jury
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ANTHROPIC_API_KEY=your_anthropic_api_key_here
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

4. **Add case details**
   
   Place your case summary PDF as `Atlas_Summary.pdf` in the project root.

### Running the Application

1. **Start the Flask server**
   ```bash
   python server.py
   ```
   The server will start on `http://localhost:5000`

2. **Open the web interface**
   
   Navigate to `http://localhost:5000` in your browser

3. **Configure and run a deliberation**
   - Set the number of jurors (1-12)
   - Set the number of deliberation rounds (1-10)
   - Click "Start Deliberation"
   - Watch the AI jury members discuss the case in real-time

## API Endpoints

### `POST /api/initialize`
Initialize a new jury deliberation session
- **Request**: `{"num_jury_members": 3}`
- **Response**: `{"session_id": "uuid", "num_members": 3, "member_info": [...]}`

### `POST /api/run_single`
Run a single jury member's turn
- **Request**: `{"session_id": "uuid", "member_index": 0, "round": 0}`
- **Response**: `{"round": 1, "member": "Alice", "personality": "...", "message": "..."}`

### `POST /api/get_verdicts`
Collect individual verdicts from all jury members
- **Request**: `{"session_id": "uuid"}`
- **Response**: `{"verdicts": [{"member": "Alice", "verdict": "guilty"}, ...]}`

### `POST /api/get_final_verdict`
Calculate final verdict based on majority vote
- **Request**: `{"session_id": "uuid"}`
- **Response**: `{"final_verdict": "Guilty"}`

### `POST /api/reset`
Reset the current session
- **Response**: `{"status": "reset"}`

## How It Works

1. **Jury Creation**: Jurors are assigned random names and personalities, distributed across three AI models
2. **Initial Round**: Each juror makes an opening statement about the case
3. **Deliberation Rounds**: Jurors respond to each other, building on the conversation history
4. **Verdict Collection**: Each juror independently votes guilty or innocent
5. **Final Verdict**: Majority vote determines the outcome

### Personality Types

The system includes 8 distinct personality types:
- Curious and idealistic (asks clarifying questions)
- Emotional (emphasizes empathy and moral responsibility)
- Rule-focused (strictly adheres to procedure)
- Skeptical (challenges assumptions)
- Technical (focuses on systems and intent)
- Pragmatic (weighs consequences)
- Detail-oriented (cites specific facts)
- Cautious (flags uncertainty)

## UI Features

- **Status Indicators**: Color-coded status messages (loading, success, error)
- **Animated Cards**: Smooth animations for jury contributions
- **Jury Member Display**: Shows all jurors with their personalities
- **Round Headers**: Clear organization of deliberation rounds
- **Verdict Display**: Color-coded individual and final verdicts
- **Responsive Design**: Modern gradient design with smooth interactions

## Dependencies

```
requests==2.32.3
flask
flask-restful
flask-cors
pypdf
google-genai
```

## Configuration

### Modifying Jury Personalities

Edit the `personalities` list in `main.py` to customize jury member types.

### Changing AI Models

Update model names in `jury/members.py`:
- OpenAI: `model` parameter in API call
- Anthropic: `model` parameter in API call
- Gemini: `model` parameter in generate_content call

### Adjusting Response Length

Modify `max_tokens` in each AI model's API call in `jury/members.py`.

---

**Note**: This is a simulation for research and educational purposes. The AI jury system is not intended for use in real legal proceedings.
