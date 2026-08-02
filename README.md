# Personal Research Agent

A lightweight multi-agent research assistant built with LangChain and Mistral AI. It automates the research workflow by searching the web, extracting relevant information, generating a structured report, and reviewing the final output.

The project is designed as a simple demonstration of how multiple AI agents can collaborate to solve a research task from start to finish.

---

## Features

* Multi-agent research workflow
* Web search using DuckDuckGo
* Automatic webpage scraping and content extraction
* Structured report generation
* AI-based report review and feedback
* Streamlit web interface
* Command-line interface for quick testing
* Easy to extend with additional agents or tools

---

## How it Works

The research process is divided into four stages:

1. **Search Agent** searches the web for relevant and recent information.
2. **Reader Agent** selects a useful source and extracts its content.
3. **Writer Chain** generates a well-structured research report.
4. **Critic Chain** reviews the report and provides constructive feedback.

This modular design makes it easy to improve or replace individual components without affecting the rest of the pipeline.

---

## Project Structure

```text
.
├── agents.py          # Search, Reader, Writer and Critic agents
├── tools.py           # Web search and scraping tools
├── pipeline.py        # Research pipeline
├── app.py             # Streamlit application
├── main.py            # Command-line interface
├── requirements.txt
└── .env
```

---

## Tech Stack

* Python
* LangChain
* Mistral AI
* Streamlit
* BeautifulSoup
* Requests
* DuckDuckGo Search
* Rich

---

## Installation

Clone the repository.

```bash
git clone https://github.com/<your-username>/Personal-Research-Agent.git
cd Personal-Research-Agent
```

Create and activate a virtual environment.

**Linux/macOS**

```bash
python -m venv .venv
source .venv/bin/activate
```

**Windows**

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install the required packages.

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root and add your Mistral API key.

```env
MISTRAL_API_KEY=your_api_key_here
```

---

## Running the Project

Start the Streamlit interface.

```bash
streamlit run app.py
```

You can also run the project from the terminal.

```bash
python main.py
```

---

## Research Pipeline

```
User Query
     │
     ▼
Search Agent
     │
     ▼
Reader Agent
     │
     ▼
Writer Chain
     │
     ▼
Critic Chain
```

Each stage produces output that is passed to the next stage until the final report and review are generated.

---

## Current Limitations

* Some websites use anti-bot protection, which may prevent content from being scraped.
* The current version focuses on a single primary source rather than combining information from multiple sources.
* Generated reports depend on the quality and availability of publicly accessible webpages.

---

## Future Improvements

Some ideas for future versions include:

* LangGraph-based orchestration
* Multi-source research and synthesis
* Citation verification
* RAG integration
* PDF export
* Streaming responses
* Research history
* Support for additional language models

---

## Contributing

Contributions are welcome. If you have ideas for improvements or find a bug, feel free to open an issue or submit a pull request.

---

## License

This project is licensed under the MIT License.
