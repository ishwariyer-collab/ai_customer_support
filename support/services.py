import google.generativeai as genai
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

class AIService:
    def __init__(self):
        self.model = None
        self._initialize_gemini()

    def _initialize_gemini(self):
        try:
            api_key = settings.GEMINI_API_KEY
            if not api_key:
                raise ValueError("GEMINI_API_KEY not found in settings")

            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel('gemini-pro')
            
            # Simple test to verify the connection
            test_response = self.model.generate_content("Test connection")
            if not test_response or not test_response.text:
                raise ValueError("Failed to get valid response from Gemini API")
                
            logger.info("Gemini API initialized successfully")
            
        except Exception as e:
            logger.error(f"Failed to initialize Gemini: {str(e)}")
            self.model = None
            raise

    def generate_response(self, ticket):
        if not self.model:
            raise ValueError("AI service not properly initialized")
        
        try:
            prompt = f"""
            As a customer support agent, please generate a professional and helpful response to the following support ticket:
            
            Category: {ticket.get_category_display()}
            Subject: {ticket.title}
            Description: {ticket.description}
            
            Please provide a response that is:
            1. Professional and courteous
            2. Addresses the specific issues mentioned
            3. Provides clear next steps or solutions
            4. Maintains a helpful and supportive tone
            """
            
            response = self.model.generate_content(prompt)
            if not response or not response.text:
                raise ValueError("Empty response received from Gemini API")
                
            return response.text
            
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            raise ValueError(f"Failed to generate response: {str(e)}")
            return "Error: Gemini API not properly configured."

        try:
            prompt = self._create_prompt(ticket)
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            logger.error(f"Error generating AI response: {e}")
            return f"Error generating response: {str(e)}"

    def _create_prompt(self, ticket):
        return f"""
        As a professional customer support agent, please provide a helpful response to the following support ticket:

        Category: {ticket.get_category_display()}
        Title: {ticket.title}
        Description: {ticket.description}

        Requirements for the response:
        1. Be professional and empathetic
        2. Address the specific issues mentioned
        3. Provide clear, actionable solutions when possible
        4. Use appropriate tone based on the ticket category
        5. Keep the response concise but comprehensive

        Generate the response now:
        """
