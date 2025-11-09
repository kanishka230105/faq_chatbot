# FAQ Chatbot

A simple chatbot that answers frequently asked questions using a CSV database. The chatbot is built with Python and Flask, providing a web interface for user interaction.

## Features

- Web-based chat interface
- CSV-based FAQ database
- Simple and intuitive user experience
- Flask backend server

## Installation

1. Clone the repository:
```bash
git clone [your-repository-url]
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

4. Open your web browser and navigate to `http://localhost:5000`

## Project Structure

- `app.py`: Main Flask application file
- `faq_chatbot.py`: Chatbot logic implementation
- `faq_data.csv`: FAQ database in CSV format
- `templates/`: HTML templates for the web interface
  - `chat.html`: Chat interface template

## Usage

1. Start the server using `python app.py`
2. Access the chatbot through your web browser
3. Type your question in the chat interface
4. The chatbot will respond with the most relevant answer from the FAQ database

## Dependencies

See `requirements.txt` for a complete list of dependencies.