t ee h# GenAI Resume & Job Matching Engine

A production-ready FastAPI backend for analyzing and matching resumes with job descriptions using AI.

## Features

- **Resume Parsing**: Extract text from PDF resumes
- **Skill Extraction**: Identify skills from both resumes and job descriptions
- **Matching Algorithm**: Calculate match score between resume and job requirements
- **AI-Powered Feedback**: Get detailed feedback on resume strength and areas for improvement
- **RESTful API**: Well-documented endpoints with Swagger UI
- **Cloud Ready**: Stateless design ready for deployment on any cloud platform

## Tech Stack

- Python 3.10+
- FastAPI
- Uvicorn (ASGI server)
- OpenAI API (for AI feedback)
- pdfplumber (PDF parsing)
- Pydantic (data validation)
- python-multipart (file uploads)
- python-dotenv (environment management)
- rapidfuzz (fuzzy string matching)

## Project Structure

```
backend/
├── app/
│   ├── main.py              # FastAPI app initialization
│   ├── config.py            # Configuration and environment variables
│   │
│   ├── api/
│   │   └── routes.py        # API endpoints
│   │
│   ├── services/
│   │   ├── resume_parser.py # PDF text extraction
│   │   ├── skill_extractor.py # Skill extraction logic
│   │   ├── matcher.py       # Resume-job matching logic
│   │   └── ai_feedback.py   # AI-powered feedback generation
│   │
│   ├── models/
│   │   └── schemas.py       # Pydantic models
│   │
│   └── utils/
│       └── file_validation.py # File upload validation
│
├── requirements.txt         # Python dependencies
└── .env.example            # Example environment variables
```

## API Documentation

Once the application is running, you can access the interactive API documentation at:
- Swagger UI: `http://localhost:8000/api/docs`
- ReDoc: `http://localhost:8000/api/redoc`

### Endpoints

#### POST /api/analyze
Analyze a resume against a job description.

**Request:**
- `Content-Type: multipart/form-data`
- Parameters:
  - `resume`: PDF file (required)
  - `job_description`: String containing the job description (required)

**Response:**
```json
{
  "match_score": 75.5,
  "matched_skills": ["Python", "FastAPI", "Docker"],
  "missing_skills": ["Kubernetes", "AWS"],
  "ai_feedback": "## Strengths\n- Strong experience with Python and FastAPI..."
}
```

#### GET /health
Check the health of the service.

**Response:**
```json
{
  "status": "healthy",
  "environment": "development",
  "debug": true
}
```

## Getting Started

### Prerequisites

- Python 3.10 or higher
- OpenAI API key (for AI feedback)

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd backend
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file based on `.env.example` and update with your configuration:
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

### Running Locally

```bash
uvicorn app.main:app --reload
```

The server will start at `http://localhost:8000`

### Running with Docker

1. Build the Docker image:
   ```bash
   docker build -t resume-matcher .
   ```

2. Run the container:
   ```bash
   docker run -d --name resume-matcher -p 8000:8000 --env-file .env resume-matcher
   ```

## Deployment

### Cloud Deployment

This application is designed to be deployed on any cloud platform that supports containerized applications:

1. **Render**
   - Connect your GitHub repository
   - Set environment variables
   - Deploy

2. **Railway**
   - Import your repository
   - Configure environment variables
   - Deploy

3. **AWS ECS**
   - Create an ECS cluster
   - Configure task definition with environment variables
   - Set up a load balancer

### Environment Variables

| Variable | Description | Required | Default |
|----------|-------------|----------|---------|
| `OPENAI_API_KEY` | OpenAI API key | Yes | - |
| `APP_ENV` | Environment (development/production) | No | `development` |
| `APP_HOST` | Host to bind to | No | `0.0.0.0` |
| `APP_PORT` | Port to listen on | No | `8000` |
| `DEBUG` | Enable debug mode | No | `False` |
| `ALLOWED_ORIGINS` | CORS allowed origins (comma-separated) | No | `http://localhost:3000,http://localhost:8000` |
| `MAX_UPLOAD_SIZE` | Maximum file upload size in bytes | No | `5242880` (5MB) |

## Testing

Run the test suite:

```bash
pytest
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with [FastAPI](https://fastapi.tiangolo.com/)
- PDF processing with [pdfplumber](https://github.com/jsvine/pdfplumber)
- AI capabilities powered by [OpenAI](https://openai.com/)
