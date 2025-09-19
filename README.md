# News Document Processor

A FastAPI application that converts .docx news documents into clean, responsive HTML newspaper layouts using OpenAI API.

## Features

- **Document Processing**: Extracts text and images from .docx files
- **Typo Correction**: Uses OpenAI to fix typing mistakes while preserving meaning
- **HTML Generation**: Creates responsive newspaper-style layouts via OpenAI
- **Image Handling**: Maintains exact article-image mapping
- **Error Handling**: Comprehensive validation and error handling

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Environment Configuration**:
   ```bash
   cp .env.example .env
   # Edit .env and add your OPENAI_API_KEY
   ```

3. **Run the Application**:
   ```bash
   python main.py
   ```

The API will be available at `http://localhost:8000`

## API Endpoints

### POST `/api/upload`
- **Description**: Upload a .docx file and get HTML newspaper layout
- **Input**: .docx file (multipart/form-data)
- **Output**: HTML content (text/html)
- **Max File Size**: 50MB

### GET `/`
- **Description**: API status
- **Output**: JSON status message

### GET `/health`
- **Description**: Health check endpoint
- **Output**: JSON health status

## Usage Example

```bash
curl -X POST "http://localhost:8000/api/upload" \
     -H "accept: text/html" \
     -H "Content-Type: multipart/form-data" \
     -F "file=@news_document.docx"
```

## Project Structure

```
newGen/
├── main.py              # FastAPI application entry point
├── requirements.txt     # Python dependencies
├── .env.example        # Environment variables template
├── routes/             # API route handlers
│   └── upload.py       # Upload endpoint
├── services/           # Business logic
│   ├── document_processor.py  # .docx processing
│   └── openai_service.py     # OpenAI API integration
├── utils/              # Utilities
│   ├── config.py       # Configuration management
│   ├── logger.py       # Logging setup
│   └── validators.py   # Input validation
└── static/             # Static files (generated images)
```

## Technical Details

- **Framework**: FastAPI with async support
- **Document Processing**: python-docx for .docx parsing
- **AI Integration**: OpenAI API for typo correction and HTML generation
- **Image Handling**: PIL for image processing
- **Validation**: Custom validators for file types and sizes
- **Logging**: Structured logging with file and console output

## Requirements

- Python 3.11+
- OpenAI API key
- Sufficient disk space for temporary image storage