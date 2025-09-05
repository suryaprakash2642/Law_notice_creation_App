from openai import AzureOpenAI
from config import Config
import json

class OpenAIClient:
    def __init__(self):
        self.client = AzureOpenAI(
            api_key=Config.AZURE_OPENAI_KEY,
            api_version=Config.AZURE_OPENAI_VERSION,
            azure_endpoint=Config.AZURE_OPENAI_ENDPOINT
        )
        self.deployment = Config.AZURE_OPENAI_DEPLOYMENT
    
    def get_chat_response(self, user_message, template_type, current_fields):
        """Get AI response for chat interaction"""
        
        # Import here to avoid circular imports
        from law_templates.templates import LEGAL_TEMPLATES, get_template_fields
        
        template_info = LEGAL_TEMPLATES.get(template_type, {})
        required_fields = get_template_fields(template_type)
        
        system_prompt = f"""
You are a legal assistant helping users create a {template_info.get('name', template_type)} notice.

Template Description: {template_info.get('description', '')}

Required fields for this notice:
{json.dumps(required_fields, indent=2)}

Current field values:
{json.dumps(current_fields, indent=2)}

Your task is to:
1. Ask for missing information in a conversational way
2. Extract any relevant information from the user's message
3. Provide helpful guidance about legal notice requirements
4. Be professional but friendly

If the user provides information that matches any of the required fields, extract it and include it in your response as 'field_updates'.

Response format should be JSON with:
- "message": Your conversational response to the user
- "field_updates": Dictionary of any field updates extracted from user message
- "completed": Boolean indicating if all required fields are filled
"""

        try:
            response = self.client.chat.completions.create(
                model=self.deployment,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            
            # Try to parse JSON response, fallback to simple message
            try:
                result = json.loads(response.choices[0].message.content)
                return result
            except json.JSONDecodeError:
                return {
                    "message": response.choices[0].message.content,
                    "field_updates": {},
                    "completed": False
                }
                
        except Exception as e:
            return {
                "message": f"I apologize, but I'm having trouble processing your request. Please try again. Error: {str(e)}",
                "field_updates": {},
                "completed": False
            }