# Prompt Experimenter, How to control the LLM

A Python application for experimenting with LLM behavior using prompts, temperature, and token control.

## Features

* Assistant personalities
  * Helpful Assistant
  * Strict Teacher
  * Funny Teacher
  * Coding Mentor
* Adjustable temperature
* Max token control
* Streaming responses
* Prompt experimentation

## Setup

Create virtual environment:

python -m venv venv

Activate environment:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt
Create `.env` file:

OPENAI_API_KEY=your_api_key_here

Run app:

python app.py
