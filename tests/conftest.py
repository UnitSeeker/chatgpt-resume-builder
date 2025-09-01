"""
Shared pytest fixtures for the ChatCV resume builder test suite.
"""

import tempfile
import shutil
import os
from pathlib import Path
from unittest.mock import Mock, MagicMock
import pytest


@pytest.fixture
def temp_dir():
    """Create a temporary directory for testing."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path)


@pytest.fixture
def sample_pdf_path(temp_dir):
    """Create a sample PDF file path for testing."""
    pdf_path = temp_dir / "sample_resume.pdf"
    # Create an empty file to simulate a PDF
    pdf_path.touch()
    return pdf_path


@pytest.fixture
def sample_html_content():
    """Provide sample HTML content for testing."""
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Test Resume</title>
    </head>
    <body>
        <h1>John Doe</h1>
        <p>Software Engineer</p>
        <p>Experience: 5 years</p>
    </body>
    </html>
    """


@pytest.fixture
def mock_chatgpt_response():
    """Mock ChatGPT API response for testing."""
    return {
        "message": "Here's an improved version of your resume with better formatting and enhanced descriptions.",
        "improved_resume": "Enhanced resume content here..."
    }


@pytest.fixture
def mock_streamlit_session_state():
    """Mock Streamlit session state for testing UI components."""
    mock_state = MagicMock()
    mock_state.chatbot = None
    mock_state.data = None
    mock_state.api_key = ""
    mock_state.user_info = {}
    return mock_state


@pytest.fixture
def sample_user_info():
    """Provide sample user information for testing."""
    return {
        "name": "John Doe",
        "email": "john.doe@example.com",
        "phone": "+1-234-567-8900",
        "location": "New York, NY",
        "summary": "Experienced software engineer with 5+ years in web development."
    }


@pytest.fixture
def mock_pdf_content():
    """Mock PDF content extraction for testing."""
    return "John Doe\nSoftware Engineer\n\nExperience:\n- 5 years in web development\n- Python, JavaScript, React"


@pytest.fixture
def mock_openai_api_key():
    """Provide a mock OpenAI API key for testing."""
    return "sk-test-mock-api-key-1234567890abcdef"


@pytest.fixture
def mock_environment_variables(monkeypatch):
    """Mock environment variables for testing."""
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test-mock-key")
    monkeypatch.setenv("STREAMLIT_SERVER_PORT", "8501")


@pytest.fixture
def mock_external_dependencies(monkeypatch):
    """Auto-use fixture to mock external API calls and file operations."""
    try:
        # Mock Chatgpt class (note the actual class name)
        mock_chatgpt = Mock()
        monkeypatch.setattr("src.chatbot.chatgpt.Chatgpt", mock_chatgpt)
    except (AttributeError, ImportError):
        # If the class doesn't exist or can't be imported, that's fine for testing
        pass
    
    try:
        # Mock PDF kit operations
        mock_pdfkit = Mock()
        monkeypatch.setattr("pdfkit.from_string", mock_pdfkit)
    except (AttributeError, ImportError):
        pass
    
    try:
        # Mock revChatGPT
        mock_revchatgpt = Mock()
        monkeypatch.setattr("revChatGPT.Official.Chatbot", mock_revchatgpt)
    except (AttributeError, ImportError):
        pass
    
    return {
        "chatgpt": mock_chatgpt if 'mock_chatgpt' in locals() else Mock(),
        "pdfkit": mock_pdfkit if 'mock_pdfkit' in locals() else Mock()
    }


@pytest.fixture
def isolated_filesystem(temp_dir, monkeypatch):
    """Create an isolated filesystem environment for testing file operations."""
    original_cwd = os.getcwd()
    monkeypatch.chdir(temp_dir)
    yield temp_dir
    monkeypatch.chdir(original_cwd)


@pytest.fixture
def config_dict():
    """Provide a sample configuration dictionary for testing."""
    return {
        "debug": False,
        "max_tokens": 2048,
        "temperature": 0.7,
        "model": "gpt-3.5-turbo",
        "timeout": 30
    }