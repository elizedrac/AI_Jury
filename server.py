"""
Flask server for AI Jury Deliberation application.

This server provides a REST API for managing jury deliberations where AI models
(OpenAI, Anthropic, Gemini) act as jury members discussing a case and reaching verdicts.
"""

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from main import initialization, run_single_jury, get_verdicts, get_final_verdict
import uuid


app = Flask(__name__)
CORS(app)  # Enable Cross-Origin Resource Sharing for frontend communication

# Store session data in memory - maps session_id to jury state
# Each session contains: memory (conversation history), members (jury objects), results, and verdicts
session_data = {}

@app.route('/')
def index():
    """Serve the main HTML file"""
    return send_from_directory('.', 'index.html')

@app.route('/api/test', methods=['GET'])
def test():
    """Test endpoint to verify API is working"""
    return jsonify({'status': 'ok', 'message': 'API is working!'})

@app.route('/api/initialize', methods=['POST'])
def initialize():
    """
    Initialize the jury with specified number of members.
    
    Creates jury members using different AI models (OpenAI, Anthropic, Gemini) with
    diverse personalities. Each member is given the case details and initial prompt.
    
    Request body: {"num_jury_members": int}
    Returns: {"session_id": str, "num_members": int, "member_info": list}
    """
    try:
        data = request.json
        num_jury_members = data.get('num_jury_members', 3)
        
        print(f"Initializing jury with {num_jury_members} members...")
        # Create jury members and initialize shared memory for the deliberation
        memory, members, results = initialization(num_jury_members)
        
        # Generate unique session ID and store jury state
        session_id = str(uuid.uuid4())
        session_data[session_id] = {
            'memory': dict(memory),  # Conversation history shared among all jurors
            'members': members,  # Jury member objects (AI model instances)
            'results': results,  # Deliberation messages collected over time
            'member_info': [{'name': m.get_name(), 'personality': m.get_personality()} for m in members]
        }
        
        print(f"Successfully initialized {len(members)} jury members")
        return jsonify({
            'session_id': session_id,
            'num_members': len(members),
            'member_info': session_data[session_id]['member_info']
        })
    except Exception as e:
        print(f"Error in initialize: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/run_single', methods=['POST'])
def run_single():
    """
    Run a single jury member's deliberation turn.
    
    Calls the AI model API for one jury member to generate their response based on
    the current conversation history. The member's contribution is added to shared memory.
    
    Request body: {"session_id": str, "member_index": int, "round": int}
    Returns: {"round": int, "member": str, "personality": str, "message": str}
    """
    try:
        data = request.json
        session_id = data.get('session_id', str(uuid.uuid4()))
        member_index = data.get('member_index', 0)
        round_num = data.get('round', 0)
        
        # Validate session exists
        if session_id not in session_data:
            return jsonify({'error': 'Session not found'}), 404
        
        session = session_data[session_id]
        members = session['members']
        memory = session['memory']
        
        # Validate member index
        if member_index >= len(members):
            return jsonify({'error': 'Invalid member index'}), 400
        
        # Generate this jury member's contribution to the deliberation
        member = members[member_index]
        print(f"Running jury member {member.get_name()} for round {round_num}")
        message = run_single_jury(member, memory, round_num)
        
        # Update shared memory with this member's message
        session['memory'] = memory
        session['results'].append({
            'round': round_num + 1,
            'member': member.get_name(),
            'message': message
        })
        
        return jsonify({
            'round': round_num + 1,
            'member': member.get_name(),
            'personality': member.get_personality(),
            'message': message
        })
    except Exception as e:
        print(f"Error in run_single: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/get_verdicts', methods=['POST'])
def get_verdicts_endpoint():
    """
    Get individual verdicts from all jury members.
    
    After deliberation rounds, each jury member is asked to vote 'guilty' or 'innocent'
    based on the full conversation history.
    
    Request body: {"session_id": str}
    Returns: {"verdicts": [{"member": str, "verdict": str}, ...]}
    """
    try:
        data = request.json
        session_id = data.get('session_id', 'current')
        
        if session_id not in session_data:
            return jsonify({'error': 'Session not found'}), 404
        
        session = session_data[session_id]
        members = session['members']
        memory = session['memory']
        
        print("Getting verdicts from all jury members...")
        # Ask each member to vote based on the full deliberation
        verdicts = get_verdicts(members, memory)
        
        # Format verdict data with member names for frontend display
        verdict_data = []
        for i, verdict in enumerate(verdicts):
            verdict_data.append({
                'member': members[i].get_name(),
                'verdict': verdict
            })
        
        # Store verdicts in session for final verdict calculation
        session['verdicts'] = verdicts
        
        return jsonify({
            'verdicts': verdict_data
        })
    except Exception as e:
        print(f"Error in get_verdicts: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/get_final_verdict', methods=['POST'])
def get_final_verdict_endpoint():
    """
    Calculate the final verdict based on majority vote.
    
    Tallies all individual verdicts and returns 'Guilty', 'Innocent', or 
    'Further deliberation needed' if there's a tie.
    
    Request body: {"session_id": str}
    Returns: {"final_verdict": str}
    """
    try:
        data = request.json
        session_id = data.get('session_id', str(uuid.uuid4()))
        
        if session_id not in session_data:
            return jsonify({'error': 'Session not found'}), 404
        
        session = session_data[session_id]
        verdicts = session.get('verdicts', [])
        
        if not verdicts:
            return jsonify({'error': 'No verdicts found. Call get_verdicts first'}), 400
        
        print("Calculating final verdict...")
        # Determine majority verdict from all jury votes
        final_verdict = get_final_verdict(verdicts)
        
        return jsonify({
            'final_verdict': final_verdict
        })
    except Exception as e:
        print(f"Error in get_final_verdict: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/reset', methods=['POST'])
def reset():
    """Reset the current session"""
    session_data.clear()
    return jsonify({'status': 'reset'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
