import os
import logging
import warnings
import json
from crewai import Agent, Task, Crew, Process, LLM, Memory
from crewai_tools import OCRTool
from app.config import GROQ_API_KEY, GROQ_MODEL, EMBEDDING_MODEL, OLLAMA_BASE_URL
from app.pricing import add_pending_price
import crewai.llms.cache as _crewai_cache

_crewai_cache.mark_cache_breakpoint = lambda msg: msg

logging.getLogger("root").setLevel(logging.CRITICAL)
logging.getLogger("crewai").setLevel(logging.CRITICAL)
logging.getLogger("litellm").setLevel(logging.CRITICAL)
warnings.filterwarnings("ignore")

os.environ["OPENAI_API_KEY"] = GROQ_API_KEY
os.environ["OPENAI_API_BASE"] = "https://api.groq.com/openai/v1"

def build_crew(image_url: str, question: str):
    llm = LLM(
        model=GROQ_MODEL,
        api_key=GROQ_API_KEY,
        temperature=0.1
    )

    memory = Memory(
        llm=llm,
        embedder={
            "provider": "ollama",
            "config": {
                "model": EMBEDDING_MODEL,
                "base_url": OLLAMA_BASE_URL
            }
        }
    )

    ocr_tool = OCRTool()

    analyst = Agent(
        role="Image Analyst",
        goal="Extract items and prices from invoice images using OCR.",
        backstory="You are an expert at reading invoices and extracting line items.",
        tools=[ocr_tool],
        llm=llm,
        verbose=False
    )

    researcher = Agent(
        role="Researcher",
        goal="Find relevant information based on the user's question.",
        backstory="You are a precise researcher.",
        llm=llm,
        verbose=False
    )

    writer = Agent(
        role="Report Writer",
        goal="Write the final report.",
        backstory="You are a skilled writer.",
        llm=llm,
        verbose=False
    )

    analyze_task = Task(
        description=f"Analyze the invoice image at {image_url} and extract all items with their prices. Return ONLY a JSON list like: [{{'item': 'name', 'price': 100}}]",
        expected_output="A JSON list of items with prices.",
        agent=analyst
    )

    research_task = Task(
        description=f"Based on the question '{question}', gather relevant information.",
        expected_output="Relevant information.",
        agent=researcher,
        context=[analyze_task]
    )

    write_task = Task(
        description="Write the final report based on the research.",
        expected_output="A complete report.",
        agent=writer,
        context=[research_task]
    )

    crew = Crew(
        agents=[analyst, researcher, writer],
        tasks=[analyze_task, research_task, write_task],
        process=Process.sequential,
        memory=memory,
        verbose=False
    )

    result = crew.kickoff()

    try:
        start_idx = result.raw.find('[')
        end_idx = result.raw.rfind(']') + 1
        if start_idx != -1 and end_idx != 0:
            json_str = result.raw[start_idx:end_idx]
            data = json.loads(json_str)
            for item in data:
                add_pending_price(item.get("item", "Unknown"), item.get("price", 0))
    except Exception as e:
        logging.error(f"Failed to parse JSON: {e}")

    return result.raw
