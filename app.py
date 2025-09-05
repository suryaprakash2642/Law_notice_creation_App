# Main Flask application entry point
from flask import Flask, render_template, request, jsonify, session, send_file
import uuid
from datetime import datetime
import os
from config import Config
from law_templates.templates import LEGAL_TEMPLATES, get_template_fields
from law_templates.pdf_generator import generate_pdf
from utils.session_manager import SessionManager
from utils.openai_client import OpenAIClient

app = Flask(__name__)
app.config.from_object(Config)

# Initialize utilities
session_manager = SessionManager()
openai_client = OpenAIClient()

@app.route('/')
def index():
    return render_template('index.html', templates=LEGAL_TEMPLATES)

@app.route('/start_session', methods=['POST'])
def start_session():
    session_id = str(uuid.uuid4())
    template_type = request.json.get('template_type')
    
    if template_type not in LEGAL_TEMPLATES:
        return jsonify({'error': 'Invalid template type'}), 400
    
    session_data = {
        'session_id': session_id,
        'template_type': template_type,
        'created_at': datetime.now().isoformat(),
        'fields_data': {},
        'current_step': 0,
        'completed': False
    }
    
    session_manager.create_session(session_id, session_data)
    session['session_id'] = session_id
    
    return jsonify({
        'session_id': session_id,
        'template_type': template_type,
        'fields': get_template_fields(template_type)
    })

@app.route('/chat', methods=['POST'])
def chat():
    session_id = session.get('session_id')
    if not session_id:
        return jsonify({'error': 'No active session'}), 400
    
    user_message = request.json.get('message')
    session_data = session_manager.get_session(session_id)
    
    if not session_data:
        return jsonify({'error': 'Session not found'}), 404
    
    # Get AI response
    ai_response = openai_client.get_chat_response(
        user_message, 
        session_data['template_type'],
        session_data['fields_data']
    )
    
    # Update session with any extracted information
    if 'field_updates' in ai_response:
        session_data['fields_data'].update(ai_response['field_updates'])
        session_manager.update_session(session_id, session_data)
    
    return jsonify({
        'response': ai_response['message'],
        'fields_data': session_data['fields_data'],
        'completed': ai_response.get('completed', False)
    })

@app.route('/update_field', methods=['POST'])
def update_field():
    session_id = session.get('session_id')
    if not session_id:
        return render_template('index.html', error='No active session')

    session_data = session_manager.get_session(session_id)
    if not session_data:
        return render_template('index.html', error='Session not found')

    fields_dict = get_template_fields(session_data['template_type'])
    fields = list(fields_dict.keys())

    # Accept all fields at once from the form
    if request.is_json:
        # For API/JS use (not used in current UI)
        for field in fields:
            if field in request.json:
                session_data['fields_data'][field] = request.json.get(field)
    else:
        for field in fields:
            if field in request.form:
                session_data['fields_data'][field] = request.form.get(field)

    # Mark as completed
    session_data['completed'] = True
    session_data['current_step'] = len(fields)
    session_manager.update_session(session_id, session_data)
    return render_template('chat.html', session_data=session_data, fields=fields)

@app.route('/generate_pdf')
def generate_pdf_route():
    session_id = session.get('session_id')
    if not session_id:
        return jsonify({'error': 'No active session'}), 400
    
    session_data = session_manager.get_session(session_id)
    if not session_data:
        return jsonify({'error': 'Session not found'}), 404
    
    template_type = session_data['template_type']
    fields_data = session_data['fields_data']
    
    pdf_path = generate_pdf(template_type, fields_data, session_id)
    
    return send_file(pdf_path, as_attachment=True, 
                    download_name=f"{template_type}_notice_{session_id[:8]}.pdf")

@app.route('/preview')
def preview():
    session_id = session.get('session_id')
    if not session_id:
        return render_template('index.html', error='No active session')
    
    session_data = session_manager.get_session(session_id)
    if not session_data:
        return render_template('index.html', error='Session not found')
    
    template_type = session_data['template_type']
    fields_data = session_data['fields_data']
    
    # Generate preview content
    template_content = LEGAL_TEMPLATES[template_type]['template']
    for field, value in fields_data.items():
        template_content = template_content.replace(f'{{{{{field}}}}}', str(value))
    
    return render_template('preview.html', 
                         content=template_content,
                         template_type=template_type)

@app.route('/chat_interface')
def chat_interface():
    session_id = session.get('session_id')
    if not session_id:
        return render_template('index.html', error='Please start a new session')
    
    session_data = session_manager.get_session(session_id)
    if not session_data:
        return render_template('index.html', error='Session not found')
    
    fields_dict = get_template_fields(session_data['template_type'])
    fields = list(fields_dict.keys())
    return render_template('chat.html', 
                         session_data=session_data,
                         fields=fields)

if __name__ == '__main__':
    app.run(debug=True)