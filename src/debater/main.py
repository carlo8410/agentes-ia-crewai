#!/usr/bin/env python
import sys
import warnings
from datetime import datetime
import os
from  dotenv  import load_dotenv
load_dotenv()

from debater.crew import Debater

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

def run():
    """
    Run the crew.
    """
    inputs = {'tema': 'Hay una nececidad de crear leyes estritas para regular los LLMs'}

    try:
        result = Debater().crew().kickoff(inputs=inputs)
        print(result.raw)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")

