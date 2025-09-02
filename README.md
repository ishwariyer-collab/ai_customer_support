# AI-Powered Customer Support System

A modern Django-based customer support system enhanced with AI capabilities using Google's Gemini API. This system helps streamline customer support operations by automating ticket classification and providing AI-assisted responses.

## Key Features

### For Customers
- Simple ticket submission interface
- Real-time ticket status tracking
- Organized ticket history
- Quick response viewing

### For Support Staff
- Comprehensive admin dashboard
- AI-powered response generation
- Visual indicators for AI vs. manual responses
- Internal note system
- Automated ticket classification
- Customizable response templates

### Technical Features
- AI Integration with Google's Gemini API
- Responsive Bootstrap-based UI
- Docker containerization
- PostgreSQL database support
- RESTful API endpoints
- Secure authentication system

## Technology Stack

- **Backend**: Django 4.x
- **Frontend**: Bootstrap 5, JavaScript
- **Database**: PostgreSQL
- **AI**: Google Gemini API
- **Container**: Docker
- **Cache**: Redis (optional)

## Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/ai_support.git
cd ai_support
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
.\venv\Scripts\activate   # Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create .env file:
```bash
cp .env.example .env
```
Edit .env and add your Gemini API key and other settings.

5. Apply migrations:
```bash
python manage.py migrate
```

6. Create a superuser:
```bash
python manage.py createsuperuser
```

7. Run the development server:
```bash
python manage.py runserver
```

## Configuration

### Environment Variables

Create a `.env` file based on `.env.example`:

#### Required Variables:
- `SECRET_KEY`: Django secret key
- `DEBUG`: Debug mode (True/False)
- `GEMINI_API_KEY`: Your Google Gemini API key
- `ALLOWED_HOSTS`: Comma-separated list of allowed hosts

#### Database Configuration:
- `POSTGRES_DB`: Database name
- `POSTGRES_USER`: Database user
- `POSTGRES_PASSWORD`: Database password
- `DB_HOST`: Database host
- `DB_PORT`: Database port

### Docker Setup

1. Build and start containers:
```bash
docker-compose up --build
```

2. Run migrations:
```bash
docker-compose exec web python manage.py migrate
```

3. Create superuser:
```bash
docker-compose exec web python manage.py createsuperuser
```

## Development

### Code Structure

```
ai_support/          # Main Django project
├── settings.py      # Project settings
├── urls.py         # Main URL routing
└── wsgi.py         # WSGI configuration

support/            # Main application
├── ai_utils.py     # AI functionality
├── models.py       # Database models
├── views.py        # View logic
├── services.py     # Business logic
└── templates/      # App templates
```

### Testing

Run the test suite:
```bash
python manage.py test
```

### API Documentation

The application provides RESTful endpoints for:
- Ticket management
- Response generation
- User authentication

## Usage Guide

### Example Scenarios

#### Scenario 1: Customer Submitting a Technical Issue
1. Customer Login:
```
URL: http://localhost:8000/login/
Email: customer@example.com
Password: your-password
```

2. Submit New Ticket:
```
Navigate to: "Submit New Ticket"
Title: "Cannot access admin dashboard"
Description: "Getting 403 error when trying to access the admin dashboard at /admin"
Category: Technical Support
```

3. View Response:
- Receive email notification when staff responds
- Login to view detailed response
- Add additional information if needed

#### Scenario 2: Staff Handling a Ticket
1. Staff Login:
```
URL: http://localhost:8000/admin/
Username: staff@example.com
Password: your-staff-password
```

2. Process New Ticket:
```
Navigate to: Dashboard > New Tickets
Select ticket: "Cannot access admin dashboard"
Click: "Generate AI Response"
Review and edit AI suggestion
Add internal note: "Checked user permissions"
Update status: "In Progress"
```

3. Resolution:
```
Add response: "I've checked your account and updated the permissions..."
Add internal note: "Updated user group to 'admin-access'"
Click: "Mark as Resolved"
```

#### Scenario 3: Testing AI Classification
1. Submit Test Tickets:
```
Technical Issue:
Title: "Server Error 500"
Description: "Getting server error when uploading files..."

Billing Issue:
Title: "Double Charged"
Description: "My credit card was charged twice for..."

Feature Request:
Title: "Dark Mode Support"
Description: "Would like to request dark mode..."
```

2. Verify Classification:
- Check auto-assigned categories
- Review AI response suggestions
- Test different response scenarios

### For Customers

### For Support Staff

1. Access the admin dashboard
2. Manage tickets:
   - View all assigned tickets
   - Generate AI responses
   - Edit and customize responses
   - Add internal notes
   - Update ticket status
3. Use AI features:
   - Click "Generate AI Response" for suggestions
   - Edit AI responses before sending
   - View AI classification results

### AI Response Generation

The system uses Google's Gemini API to:
1. Classify incoming tickets
2. Generate context-aware responses
3. Provide response suggestions

## Security Considerations

- API keys are stored securely in environment variables
- User authentication required for all operations
- Staff-only access to admin features
- CORS configuration for API security
- Rate limiting on API endpoints

## Quick Start Testing Guide

### 1. Initial Setup Test
```bash
# Clone and setup
git clone <repository-url>
cd ai_customer_support
python -m venv venv
source venv/bin/activate  # or .\venv\Scripts\activate on Windows
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your Gemini API key

# Initialize database
python manage.py migrate
python manage.py createsuperuser

# Start server
python manage.py runserver
```

### 2. Test User Workflows

#### A. Customer Flow Test
1. Create New Account:
```
URL: http://localhost:8000/register/
- Fill in registration form
- Verify email (if enabled)
- Login with credentials
```

2. Submit Test Tickets:
```
Submit multiple ticket types:
- Technical issue
- Billing question
- Feature request
- General inquiry

Check each for:
- Correct AI classification
- Proper status updates
- Email notifications
```

3. Test Customer Features:
```
- View ticket history
- Add responses to existing tickets
- Check status updates
- Test file attachments
```

#### B. Staff Flow Test
1. Access Admin Interface:
```
URL: http://localhost:8000/admin/
- Login as superuser
- Navigate to support dashboard
```

2. Process Tickets:
```
For each ticket type:
1. Generate AI response
2. Edit response
3. Add internal notes
4. Update ticket status
5. Test priority settings
```

3. Test AI Features:
```
Verify AI responses for:
- Technical questions
- Billing issues
- Feature requests
- Compare response quality
```

### 3. Common Test Cases
```
1. Authentication:
   - Failed login attempts
   - Password reset
   - Session management

2. Ticket Management:
   - Create/Read/Update/Delete
   - File attachments
   - Status transitions
   - Priority changes

3. AI Integration:
   - Response generation
   - Classification accuracy
   - Response customization

4. User Interface:
   - Responsive design
   - Form validations
   - Error messages
   - Success notifications
```

## Contributing

## Troubleshooting

Common issues and solutions:
- Database connection errors: Check PostgreSQL configuration
- AI response failures: Verify Gemini API key
- Docker issues: Check container logs


## Support

For support and questions:
- Open an issue on GitHub
- Contact the development team
- Check documentation

MIT License
