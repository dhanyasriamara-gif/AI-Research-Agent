# \# 🔍 AI Research Agent

# 

# An AI-powered research assistant that searches the internet and generates clear answers with supporting source links.

# 

# \## 🚀 Project Overview

# 

# The AI Research Agent accepts a research question, searches relevant information using Tavily, and generates an easy-to-understand answer using Groq AI.

# 

# \## 🛠️ Technologies Used

# 

# \- Python

# \- Streamlit – User Interface

# \- Tavily API – Web Search

# \- Groq API – AI Answer Generation

# \- Python-dotenv – Environment Variable Management

# 

# \## ✨ Features

# 

# \- Enter any research question.

# \- Automatically search the internet.

# \- Generate answers using AI.

# \- Display supporting source links.

# \- Simple and user-friendly interface.

# 

# \## ⚙️ Installation and Setup

# 

# \### 1. Clone the repository

# 

# ```bash

# git clone https://github.com/dhanyasriamara-gif/AI-Research-Agent.git

# ```

# 

# \### 2. Open the project folder

# 

# ```bash

# cd AI-Research-Agent

# ```

# 

# \### 3. Create a virtual environment

# 

# ```bash

# python -m venv venv

# ```

# 

# \### 4. Activate the virtual environment

# 

# ```bash

# source venv/Scripts/activate

# ```

# 

# \### 5. Install required packages

# 

# ```bash

# pip install -r requirements.txt

# ```

# 

# \### 6. Configure API keys

# 

# Create a `.env` file and add:

# 

# ```text

# GROQ\_API\_KEY=your\_groq\_api\_key

# TAVILY\_API\_KEY=your\_tavily\_api\_key

# ```

# 

# Replace the placeholders with your own API keys. Never upload the `.env` file to GitHub.

# 

# \### 7. Run the application

# 

# ```bash

# python -m streamlit run app.py

# ```

# 

# \## ▶️ How to Use

# 

# 1\. Open the application in your browser.

# 2\. Enter your research question.

# 3\. Click the \*\*Research\*\* button.

# 4\. Wait for the AI to search the web.

# 5\. Read the generated answer and supporting source links.

# 

# \## 🔐 Security

# 

# API keys are stored securely in the `.env` file and excluded from GitHub using `.gitignore`.

# 

# \## 👩‍💻 Author

# 

# \*\*Dhanya Sri\*\*

# 

# GitHub: https://github.com/dhanyasriamara-gif

# 

# \---

# 

# \*AI Research Agent – Search, Research and Learn with AI.\*

# 


## 📸 Application Screenshot

![AI Research Agent](research-agent-screenshot.png)

## 🧪 Example Runs

The following research questions were tested using the AI Research Agent.

### Example 1: Photosynthesis
**Question:** What is photosynthesis?

**Result:** The agent generated an explanation of photosynthesis and provided Wikipedia source links.

### Example 2: Artificial Intelligence
**Question:** What are the latest developments in artificial intelligence in 2026?

**Result:** The agent gathered web and Wikipedia information and generated a structured answer with source citations.

### Example 3: Antimicrobial Resistance
**Question:** What are the causes, symptoms, diagnosis, and treatment of antimicrobial resistance?

**Result:** The agent generated a research answer and displayed supporting source links.

## 🛠️ Agent Architecture

- **Web Search:** Uses Tavily to search the internet.
- **Wikipedia Search:** Retrieves general background information from Wikipedia.
- **Dynamic Tool Selection:** The AI model chooses which available tool to use.
- **Agent Loop:** Examines tool results and can decide whether another search is needed.
- **Step Limit:** Maximum of 5 tool-call steps per research request.
- **Source Citations:** Final answers include numbered citations linked to retrieved sources.
