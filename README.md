# Job Application Assistant

A sophisticated Streamlit application that uses AI agents to find relevant job postings and generate personalized cover letters.

## Features

- 📄 **Resume Upload**: Support for PDF, DOCX, and TXT formats
- 🔍 **Job Search**: AI-powered agent searches the web for matching job postings
- ✍️ **Cover Letter Generation**: Personalized cover letters tailored to each job
- 📊 **Job Listings**: Interactive table with company details and application links
- 📥 **Export**: Download generated cover letters as DOCX

## Project Structure

```
job-application-assistant/
├── app.py                          # Main entry point
├── config/settings.py              # Configuration management
├── core/
│   ├── agent.py                    # Agent creation
│   └── prompts.py                  # Prompt templates
├── services/
│   ├── document_processor.py       # File extraction
│   ├── job_parser.py               # Job parsing
│   └── document_generator.py       # DOCX generation
├── tools/search.py                 # Internet search tool
├── ui/
│   ├── components.py               # UI components
│   └── state.py                    # Session state
├── utils/helpers.py                # Utility functions
└── tests/                          # Unit tests
```

## Setup

### 1. Clone and Install

```bash
git clone <repository-url>
cd job-application-assistant
pip install -r requirements.txt
```

### 2. Configure Environment

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Add your API keys:

```
OPENAI_API_KEY=your-openai-api-key
OPENAI_MODEL=gpt-4o-mini
TAVILY_API_KEY=your-tavily-api-key
```

### 3. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## Usage

1. **Upload Resume**: Select your resume file (PDF, DOCX, or TXT)
2. **Set Preferences**: Enter target job title, location, and optional skills
3. **Click Run**: Let the AI agents find jobs and generate cover letters
4. **View Results**: See job listings and download cover letters

## Configuration

Edit `config/settings.py` to customize:

- LLM model and temperature
- Maximum number of jobs (default: 5)
- Maximum resume length for processing
- Maximum cover letter word count (default: 150)

## API Keys

- **OpenAI**: Get from https://platform.openai.com/api-keys
- **Tavily**: Get from https://tavily.com

## Requirements

- Python 3.8+
- OpenAI API key
- Tavily API key

## Development

### Running Tests

```bash
pytest tests/
```

### Adding New Features

1. Create appropriate module in relevant package
2. Add unit tests in `tests/`
3. Update documentation

## Troubleshooting

**"OPENAI_API_KEY not set"**: Ensure your `.env` file has the correct API key

**"TAVILY_API_KEY not set"**: Verify Tavily API key in environment variables

**No jobs found**: Try different search keywords or adjust target title

## License

MIT License - see LICENSE file for details

## Author

Created with ❤️ for job seekers

