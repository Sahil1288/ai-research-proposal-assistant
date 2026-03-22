# AI Research Proposal Assistant 🚀

## Overview
This is an end-to-end Generative AI application that helps researchers generate structured research proposals from uploaded academic papers.

## Features
- Upload research PDFs
- Generate research topics using LLM
- Select topic and generate proposal
- Support for:
  - Default template
  - Uploaded template
  - Manual template
- Proposal evaluation (structure + quality)
- Proposal improvement based on feedback
- Export proposal to DOCX

## Tech Stack
- Streamlit
- LangChain
- FAISS
- Groq LLM
- Python

## Live App
https://ai-research-proposal-assistant-ic4rrcqhkj7kieozqjfyox.streamlit.app/

## How it Works
1. Upload PDFs
2. System creates embeddings
3. Retrieves relevant chunks
4. Generates topics
5. Generates structured proposal
6. Evaluates and improves proposal

## Future Improvements
- Add citation formatting (APA/MLA)
- Add multi-user support
- Improve evaluation accuracy

## How to Run Locally
1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Add your API key in `config.json`
4. Run: `streamlit run app.py`
