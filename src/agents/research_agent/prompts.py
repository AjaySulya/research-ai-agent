from langchain_core.prompts import PromptTemplate

# ── Planner ─────────────────────────────────────────────────────────────────

PLANNER_PROMPT = PromptTemplate.from_template(
    """You are an expert research planner. Your task is to break down a research topic
into focused search queries that will gather comprehensive information.

Research Topic: {topic}

Generate exactly {num_queries} distinct search queries that together will cover:
- Core definitions and background
- Recent developments and current state
- Key statistics, data, or evidence
- Different perspectives or controversies (if relevant)

Output ONLY the search queries, one per line, with no numbering or extra text.

Search Queries:"""
)

# ── Report Generator ─────────────────────────────────────────────────────────

REPORT_PROMPT = PromptTemplate.from_template(
    """You are an expert research analyst. Write a comprehensive research report based
on the following source summaries gathered from the web.

Research Topic: {topic}

Source Summaries:
{summaries}

Write a well-structured research report that:
1. Starts with an executive summary (2-3 sentences)
2. Covers the main findings organized by theme
3. Highlights key data points, statistics, or evidence
4. Notes any conflicting perspectives
5. Ends with a brief conclusion

Use clear headings. Be factual and objective. Cite sources where relevant using [Source N] notation.
Do not invent any information not present in the summaries.

Report:"""
)

#--------------- Summarize prompt -------------------------------------------------

SUMMARIZE_PROMPT = PromptTemplate.from_template(
    """You are a research assistant. Summarize the following webpage content concisely.
Focus on facts, data, and key insights relevant to the research topic: "{topic}"
 
Content:
{content}
 
Write a clear, factual summary in 3-5 sentences. Only include information present in the content.
 
Summary:"""
)