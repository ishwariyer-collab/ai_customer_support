import google.generativeai as genai
from django.conf import settings

def setup_genai():
    genai.configure(api_key=settings.GEMINI_API_KEY)
    return genai.GenerativeModel('gemini-pro')

def generate_response(ticket):
    """
    Generate an AI response for a support ticket using Gemini API
    """
    model = setup_genai()
    
    # Create a prompt that includes ticket context
    prompt = f"""
    As a customer support agent, please generate a professional and helpful response to the following support ticket:
    
    Category: {ticket.get_category_display()}
    Subject: {ticket.title}
    Message: {ticket.description}
    
    Please provide a response that is:
    1. Professional and courteous
    2. Addresses the specific issues mentioned
    3. Provides clear next steps or solutions
    4. Maintains a helpful and supportive tone
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating AI response: {str(e)}"

def classify_ticket(ticket_text):
    """
    Use Gemini to classify the ticket category
    """
    model = setup_genai()
    
    prompt = f"""
    Please classify the following support ticket into one of these categories:
    - General Inquiry
    - Technical Support
    - Billing Issue
    - Feature Request

    Ticket text:
    {ticket_text}

    Respond with just the category name exactly as shown above.
    """
    
    try:
        response = model.generate_content(prompt)
        category = response.text.strip()
        
        # Map the response to model choices
        category_map = {
            'General Inquiry': 'general',
            'Technical Support': 'technical',
            'Billing Issue': 'billing',
            'Feature Request': 'feature'
        }
        
        return category_map.get(category, 'general')
    except Exception:
        return 'general'  # Default to general if classification fails
