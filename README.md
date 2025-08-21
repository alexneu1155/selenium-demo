# Selenium Python Project

A Python project for web automation using Selenium WebDriver.

## Setup

1. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Project Structure

```
.
├── main.py           # Main example script with Selenium demos
├── tests/            # Test directory for pytest tests  
├── drivers/          # Directory for browser drivers (auto-managed)
├── requirements.txt  # Python dependencies
└── .gitignore       # Git ignore file
```

## Usage

Run the example script:
```bash
python main.py
```

The script includes two examples:
1. **Google Search** - Performs an automated Google search
2. **Form Interaction** - Demonstrates interacting with form elements

## Features

- Automatic ChromeDriver management via webdriver-manager
- Example functions for common Selenium operations
- Ready for pytest testing framework
- Support for headless browser mode

## Dependencies

- **selenium** - Web browser automation
- **webdriver-manager** - Automatic driver management
- **pytest** - Testing framework
- **pytest-html** - HTML test reports
- **python-dotenv** - Environment variable management

## Tips

- To run in headless mode, uncomment the headless option in `setup_driver()`
- ChromeDriver is automatically downloaded and managed
- Create test files in the `tests/` directory with `test_` prefix