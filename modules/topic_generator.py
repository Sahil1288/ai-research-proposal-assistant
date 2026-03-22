import re
def generate_topics(llm, query, retrieved_chunks, n_topics=5):  # ✅ fixed order
    context = ""
    for chunk in retrieved_chunks:
        if hasattr(chunk, "metadata"):
            source = chunk.metadata.get("source", "Unknown")
            page = chunk.metadata.get("page", 0) + 1
            content = chunk.page_content
        else:
            source = "Unknown"
            page = "N/A"
            content = str(chunk)   # ✅ use the local `content` variable

        context += f"""
Source: {source}
Page: {page}
Content:
{content}
---------------------
"""                                # ✅ use `content`, not `chunk.page_content`

    prompt = f"""
You are an expert research analyst.
A researcher wants to discover research directions.

User Query:
{query}

Relevant Research Context:
{context}

Task:
Generate {n_topics} research topics related to the user query.
For each topic provide:
1. Topic Title (max 6 words)
2. Short Summary (5 sentences)
3. Sources (paper name + page)


Instruction:
1. Follow Markdown Formatting.
2. Do not Haluciante or add pointsfrom yourself.Striclty keep to the documnets uploaded.

Return in this Exact format:
### Topic 1:
Summary:
Sources:

### Topic 2:
Summary:
Sources:
"""
    response = llm.invoke(prompt)
    output = response.content
    output_final = output.replace("Summary:","\n#### **Summary**:")
    output_final = output_final.replace("Sources","\n#### **Sources**:")
    output_final = re.sub(
    r'(### Topic\s*\d+\s*:\s*)\n\s*([^\n]+)',
    r'\1\2',
    output_final
    )
    output_final = re.sub(
    r'(### Topic\s*\d+\s*:)(\S)',
    r'\1 \2',
    output_final
    )
    return output_final