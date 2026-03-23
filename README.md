# AI Research Proposal Assistant 🚀

A production-deployed, end-to-end Generative AI application that 
automates the generation of structured research proposals from 
academic PDFs using Retrieval-Augmented Generation (RAG).

🔗 **Live App:** https://ai-research-proposal-assistant-ic4rrcqhkj7kieozqjfyox.streamlit.app/

---

## What It Does

Researchers upload academic papers and the system:
1. Processes and chunks the PDFs into a searchable vector database
2. Retrieves semantically relevant content using FAISS embeddings
3. Generates structured research topics using an LLM
4. Produces a full research proposal aligned with the selected topic
5. Evaluates the proposal for structure and quality
6. Improves the proposal based on user feedback
7. Exports the final proposal as a formatted DOCX file

---

## Architecture
```
PDF Upload → Text Extraction → Chunking → FAISS Embeddings
                                                ↓
User selects topic ← LLM Topic Generation ← Semantic Retrieval
        ↓
Proposal Generation (LangChain + Groq LLM)
        ↓
Evaluation → Feedback → Improvement Loop
        ↓
DOCX Export
```

---

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| LLM Orchestration | LangChain |
| LLM Provider | Groq |
| Vector Database | FAISS |
| Embeddings | LangChain Embeddings |
| PDF Processing | PyPDF / LangChain Document Loaders |
| Export | python-docx |
| Deployment | Streamlit Cloud |
| Version Control | GitHub |

---

## Key Features

- **Multiple proposal templates** — default, uploaded, or manual
- **RAG pipeline** — ensures proposals are grounded in the 
  uploaded research content, not hallucinated
- **Evaluation layer** — scores proposals on structure and quality
- **Improvement loop** — refines proposals based on specific feedback
- **DOCX export** — production-ready formatted document output

---

## How to Run Locally
```bash
# Clone the repository
git clone https://github.com/Sahil1288/ai-research-proposal-assistant

# Install dependencies
pip install -r requirements.txt

# Add your Groq API key
# Create config.json and add: {"api_key": "your_groq_api_key"}

# Run the app
streamlit run app.py
```

---

## Project Structure
```
ai-research-proposal-assistant/
│
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── config.json            # API configuration (not committed)
├── README.md              # Project documentation
```

---

## Why This Project

This application demonstrates end-to-end GenAI product development:
- **Data ingestion** — PDF processing and chunking
- **Vector search** — FAISS-based semantic retrieval
- **LLM orchestration** — LangChain pipeline design
- **Prompt engineering** — structured proposal generation
- **Evaluation** — output quality assessment
- **Production deployment** — live on Streamlit Cloud

---

## Future Improvements

- Add citation formatting (APA / MLA / Chicago)
- Multi-user support with session management
- Support for additional LLM providers (OpenAI, Anthropic)
- Enhanced evaluation using reference-based scoring
- API endpoint for programmatic access

---

## Author

**Sahil Saxena**
- LinkedIn: https://www.linkedin.com/in/sahilsaxena-97659770
- GitHub: https://github.com/Sahil1288
