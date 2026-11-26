
import json

from langchain_openai import ChatOpenAI
from pydantic import BaseModel
from typing import Literal

from dotenv import load_dotenv

load_dotenv()

class EarningsAnalysis(BaseModel):
      company: str
      # Literal limits the allowed values to Positive, Neutral or Negative
      outlook: Literal["Positive", "Neutral", "Negative"]
      summary: str
      growth_signals: list[str]
      risk_signals: list[str]

def analyze_transcript(transcript_data: dict) -> dict:

    """
    Analyze management commentary using an LLM

    Args:
        transcript_data: Dictionary containing company and transcript.

    Returns:
        Dictionary containing strcutured earnings insights.

    """

    # creates the ChatOpenAI client
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0
    )

    # Extracts company and transcript from the dictionary
    company = transcript_data["company"]
    transcript = transcript_data["transcript"]

    # Building the prompt using f-string
    prompt = f"""
    You are an equity research analyst at Dhyanful Finance.

    Analyse the following earnings commentary for {company}.

    Identify:
    1. Growth opportunities
    2. Business risks
    3. Management's overall outlook

    Use only the supplied commentary.
    Do not invent financial figures or forecasts.

    Commentary:
    {transcript}
    """

    #response = llm.invoke(prompt)
    #print(response.content)

    # Configures structured output using EarningsAnalysis
    structured_llm = llm.with_structured_output(EarningsAnalysis)

    # Calls the LLM with invoke()
    response = structured_llm.invoke(prompt)

    # Receives a pydantic object and print its contents
    print(type(response))

    # model_dump() converts the Pydantic model into a Python dictionary. 
    # BaseModel provides schema-based validation and methods such as model_dump().
    print(response.model_dump())

    # return a dictionary
    return response.model_dump()

if __name__ == "__main__":

        # creating a sample dictionary
        sample = {
        "company": "INFY",
        "transcript": (
            "AI services demand remains strong, but "
            "discretionary client spending is slowing "
            "due to macroeconomic uncertainty."
        )
    }
        # calls the function
        analyze_transcript(sample)
        