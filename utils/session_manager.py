import json
import os
from datetime import datetime, timedelta

class SessionManager:
    def __init__(self, sessions_dir='sessions'):
        self.sessions_dir = sessions_dir
        if not os.path.exists(sessions_dir):
            os.makedirs(sessions_dir)
    
    def create_session(self, session_id, session_data):
        """Create a new session"""
        session_file = os.path.join(self.sessions_dir, f"{session_id}.json")
        with open(session_file, 'w') as f:
            json.dump(session_data, f, indent=2)
    
    def get_session(self, session_id):
        """Retrieve session data"""
        session_file = os.path.join(self.sessions_dir, f"{session_id}.json")
        if os.path.exists(session_file):
            with open(session_file, 'r') as f:
                return json.load(f)
        return None
    
    def update_session(self, session_id, session_data):
        """Update session data"""
        session_data['updated_at'] = datetime.now().isoformat()
        self.create_session(session_id, session_data)
    
    def delete_session(self, session_id):
        """Delete a session"""
        session_file = os.path.join(self.sessions_dir, f"{session_id}.json")
        if os.path.exists(session_file):
            os.remove(session_file)
    
    def cleanup_old_sessions(self, hours=24):
        """Clean up sessions older than specified hours"""
        cutoff_time = datetime.now() - timedelta(hours=hours)
        
        for filename in os.listdir(self.sessions_dir):
            if filename.endswith('.json'):
                file_path = os.path.join(self.sessions_dir, filename)
                file_time = datetime.fromtimestamp(os.path.getctime(file_path))
                
                if file_time < cutoff_time:
                    os.remove(file_path)