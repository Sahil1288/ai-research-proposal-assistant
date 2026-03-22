import re

def generate_proposal(llm, topic, retrieved_chunks, template=None):

    context = ""
    sources = []
  
    
    for chunk in retrieved_chunks:

        # ✅ Handle both Document & string
        if hasattr(chunk, "metadata"):
            source = chunk.metadata.get("source", "Unknown")
            page = chunk.metadata.get("page", 0) + 1
            content = chunk.page_content
        else:
            source = "Unknown"
            page = "N/A"
            content = str(chunk)

        context += f"""
Source: {source}
Page: {page}

Content:
{content}


----------------
"""

        sources.append(f"{source} (Page {page})")

    # Remove duplicate sources
    sources = list(set(sources))
    sources_text = "\n".join(sources[:5])  # limit to top 5

    # ✅ Case 1: Template provided
    if template:
        prompt = f"""
You are an expert research proposal writer.

CRITICAL INSTRUCTION:

- DO NOT generate any title
- DO NOT generate any heading above sections
- The title is already provided externally
- Start directly with the first section (e.g., ## Introduction)

If you generate a title, the output will be considered incorrect.

Topic:
{topic}

Context:
{context}

STRICT INSTRUCTIONS MUST FOLLOW:

- You MUST follow the EXACT template Structure and Generate content under each section related to the topic:
- Do Not add Sections From Your side.
{template}

Also include a final section:
## References
{sources_text}

Instruction
1. Strictly Use Markdown headings (#, ##).
2. Do not Hallucinate
3. Do not add anything from your side stick to updloaded documnets.
4. Title is already beng generted belowso need to bring your own title.

"""

    # ✅ Case 2: No template
    else:
        prompt = f"""
You are an expert research proposal writer.

CRITICAL INSTRUCTION FOLLOW THEM STRICTLY:

- DO NOT generate any title
- DO NOT generate any heading above sections
- The title is already provided externally
- Start directly with the first section (e.g., ## Introduction)

If you generate a title, the output will be considered incorrect.

Topic:
{topic}

Context: From Contextdo not bring topic title or header
{context}

Write a detailed research proposal with:
Poposal Structure
## Introduction
(content)
## Problem Statement
(content)
## Objectives
(content)
## Methodology
(content)
## Expected Outcomes
(content)
## Conclusion
(content)

Also include a final section:

## References
{sources_text}

Instruction
1. Do not Hallucinate
2. Do not add anything from your side stick to updloaded documnets.
3.Always follow the structure of proposal mentioned above
4.Strictly Use Markdown headings (#, ##).
5. Title is already beng generted belowso need to bring your own title.
6. Do not bring the Proposal structure header in the Proposal
"""

    response = llm.invoke(prompt)
    response_text = response.content
    clean_topic = re.sub(r'^Topic\s*\d+\s*:\s*', '', topic).strip()
    clean_topic = clean_topic.replace("**", "").strip()
    title_section = f"# {clean_topic}\n\n"

    response_text = re.sub(r'\*\*(.*?)\*\*\n=+', r'# \1', response_text)

    final_output = title_section + response_text

    return final_output