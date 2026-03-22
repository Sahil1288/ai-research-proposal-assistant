import streamlit as st
import os
import re
import shutil
from modules.pdf_loader import load_pdfs
from modules.text_chunker import chunk_documents
from modules.vector_store import create_vector_store
from modules.retriever import retrieve_chunks
from modules.topic_generator import generate_topics
from modules.llm_loader import load_llm
from modules.proposal_generator import generate_proposal
from modules.template_loader import load_docx_template
from modules.template_loader import load_pdf_template
from modules.template_loader import manual_template
from modules.evaluator import evaluate_proposal
from modules.improver import improve_proposal
from modules.exporter import export_to_docx


llm = load_llm()

st.set_page_config(page_title = "AI Research Assitant")

st.title("­ЪДа AI Research Proposal Assistant")

st.write("Welcome! Upload research papers and generate proposals.")

#File uploader

uploaded_files = st.file_uploader(
             "Upload PDF Files",
             type = ["pdf"],
             accept_multiple_files = True)
             
# Show Files uploaded
if uploaded_files:
    if os.path.exists("data"):
        shutil.rmtree("data")
    os.makedirs("data")
    st.subheader("Uploaded Files:")
    
    for file in uploaded_files:
        file_path = os.path.join("data",file.name)
        
        with open(file_path,"wb") as f:
            f.write(file.getbuffer())
            
        st.write(f"Saved: {file.name}")
        
 #Loading and Chunking Documents
if st.button ("Process Document"):
    with st.spinner("Processing Documents..."):
        documents = load_pdfs("data")
        chunks = chunk_documents(documents)
             
        st.write(f"Document Loaded: {len(documents)}")
        st.write(f"Chunks Created: {len(chunks)}")
             
        # Creating Vector Database
        if os.path.exists("vector_db"):
            shutil.rmtree("vector_db")
        vectorstore = create_vector_store(chunks)
            
        st.write("Vector Database created Successfully")
            
        st.session_state.vectorstore = vectorstore
        st.write("Saved the Vector database in session")

st.subheader("Ask Your Query")        
query = st.text_input("Enter your Research Topic")
if query:
    #get vector store
    vectorstore = st.session_state.get("vectorstore",None)
    
    if vectorstore is None:
        st.error("Please process the Documents first")
    else:
        retrieved_chunks = retrieve_chunks(vectorstore,query,k=8)
        
        st.session_state.retrieved_chunks = retrieved_chunks
        
        st.subheader("Top relevant Chunks")
        
        for i,doc in enumerate(retrieved_chunks):
            st.write(f"### Chunk {i+1}")
            st.write(doc.page_content[:300])
            st.write ("-----") 

# -------------------------------
# Generate Topics
# -------------------------------
if "retrieved_chunks" in st.session_state:
    st.subheader("Generate Research Topics")
    
    num_topics = st.slider("Number of Topics", 1, 10, 2)
    
    if st.button("Generate Topic"):
        
        with st.spinner("Generating Topics...."):
            retrieved_chunks = st.session_state.retrieved_chunks
            
            topics =    generate_topics(llm, query, retrieved_chunks, num_topics)
            st.session_state.topics = topics
            
            topics_list = []
            for line in topics.split("\n"):
                line = line.strip()
                if line.lower().startswith("### topic") and ":" in line:
                    clean_line = re.sub(r'^#+\s*', '', line).strip()
                    topics_list.append(clean_line)
        
        st.session_state.topics_list = topics_list  # ? consistent key name

# ? Display generated topics (outside button block)
if "topics" in st.session_state:
    st.subheader("Generated Topics")
    st.write(st.session_state.topics)
    st.write("----")

# ? Same key used to save AND check
if "topics_list" in st.session_state and st.session_state.topics_list:
    st.subheader("Please Select a topic for which you want to generate a proposal")
    
    selected_topic = st.radio(
        "Please Choose One Topic for Proposal Generation",
        st.session_state.topics_list  # ? reading from session state, not local var
    )
    
    st.session_state.selected_topic = selected_topic
    st.subheader("Selected Topic")
    st.write(st.session_state.selected_topic)
    
# -------------------------------
# Proposal generation
# -------------------------------    
if "selected_topic" in st.session_state:
    st.subheader("Generate Research Proposal")
    
    if st.button("Generate Proposal"):
        st.session_state.show_template_options = True
        # ? Clear old proposal when starting fresh
        if "proposal" in st.session_state:
            del st.session_state.proposal

    if st.session_state.get("show_template_options", False):
        st.subheader("Choose Template Option")
        
        template_option = st.radio(
            "Select how you want to provide template:"  ,
            ["Use Default", "Upload Template", "Enter Manually"],
            key="template_option_radio"
        )
        
        # ? Clear proposal when user switches template option
        if st.session_state.get("last_template_option") != template_option:
            if "proposal" in st.session_state:
                del st.session_state.proposal
            st.session_state.template = None
        st.session_state.last_template_option = template_option

        # ? Use Default
        if template_option == "Use Default":
            st.session_state.template = None
            ready_to_generate = True  # ? always ready for default

        # ? Upload Template
        elif template_option == "Upload Template":
            uploaded_template = st.file_uploader(
                "Upload Template (DOCX or PDF)",
                type=["docx", "pdf"]
            )
            if uploaded_template:
                if uploaded_template.name.endswith(".docx"):
                    st.session_state.template = load_docx_template(uploaded_template)
                elif uploaded_template.name.endswith(".pdf"):
                    st.session_state.template = load_pdf_template(uploaded_template)
                st.success("Template uploaded successfully!")
                ready_to_generate = True  # ? ready only after upload
            else:
                ready_to_generate = False  # ? not ready until file uploaded

        # ? Manual Template
        elif template_option == "Enter Manually":
            manual_input = st.text_area(
                "Enter headings (one per line)",
                placeholder="Introduction\nObjectives\nMethodology\nConclusion"
            )
            if manual_input:
                headings = manual_input.split("\n")
                topic = st.session_state.selected_topic
                headings_with_title = [topic] + headings
                st.session_state.template = manual_template(headings)
                st.success("Manual template created!")
                ready_to_generate = True  # ? ready only after input
            else:
                ready_to_generate = False  # ? not ready until text entered

        # ? Button appears for all, but disabled until ready
        if st.button("Generate Now", disabled=not ready_to_generate):
            with st.spinner("Generating proposal..."):
                proposal = generate_proposal(
                    llm,
                    st.session_state.selected_topic,
                    st.session_state.retrieved_chunks,
                    st.session_state.get("template", None)
                )
                st.session_state.proposal = proposal
                st.session_state.show_template_options = False

# ? Show Proposal outside everything
if "proposal" in st.session_state:
    st.subheader("Generated Proposal")
    st.markdown(st.session_state.proposal)
    st.write("----")
    st.write("Please Note: If you Wish  to Regenerate the Proposal Please click Generate Again Button below")
    if st.button("🔄 Generate Again"):
        keys_to_clear = [
            "proposal",
            "template",
            "show_template_options",
            "last_template_option",
            "template_option_radio",
            "evaluation",
            "improved"
        ]
        for key in keys_to_clear:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()
# -------------------------------
# Proposal Evaluation
# -------------------------------    

if "proposal" in st.session_state:
    
    st.subheader("Evaluate Proposal")
    
    if st.button("Evaluate Proposal"):
        
        with st.spinner("Evaluating Proposal......"):
            
            evaluation = evaluate_proposal(llm,
                                 st.session_state.proposal)
            
            st.session_state.evaluation = evaluation
            
# -------------------------------
# Evaluation Result
# -------------------------------  

if "evaluation" in st.session_state:
    st.write("Evaluation Result")
    st.markdown(st.session_state.evaluation) 

# -------------------------------
#User Feedback Improvement
# -------------------------------     

if "proposal" in st.session_state:
    
    st.subheader("Would you like Imrpove or Update the Proposal")
    
    improve_choice = st.radio("Please Select an option:",
                              ["No, this looks good","Yes, I want to improve it"]
                              )

# -------------------------------
#Downloading Proposal
# ------------------------------- 

if "proposal" in st.session_state and improve_choice == "No, this looks good":
    
    st.subheader("Download Proposal")
    
    docx_file = export_to_docx(st.session_state.proposal)
    
    st.download_button(
                       label = "Download to docx",
                       data = docx_file,
                       file_name = "Research Proposal.docx",
                       mime = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                       )

if "proposal" in st.session_state and improve_choice == "Yes, I want to improve it":
    
    st.subheader("Please Provide you Feedback")
    
    user_feedback = st.text_area("what would you like to improve?",
                                 placeholder="Example:\n- Improve introduction\n- Add technical depth\n- Make methodology clearer"       
                                )
    
    if st.button("Improve Proposal"):
        
        if user_feedback.strip():
            
            with st.spinner("Improving Proposal....."):
                
                improved = improve_proposal(llm,
                                            st.session_state.proposal,
                                            user_feedback
                                            )
                st.session_state.improved = improved
                
        else:
            
            st.warning("Please Provide your feedback first")
            
            
# -------------------------------
#Improved Proposal Result
# ------------------------------- 
if "improved" in st.session_state:
    st.write("Improved Proposal")
    st.markdown(st.session_state.improved)
    
    # -------------------------------
    #Downloading Proposal
    # -------------------------------
    
    docx_file = export_to_docx(st.session_state.improved)  # ? use "improved" key
    
    st.download_button(
        label="Download Improved Proposal",
        data=docx_file,
        file_name="Improved_Research_Proposal.docx",
        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    )