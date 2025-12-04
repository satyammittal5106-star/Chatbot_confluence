# llm.py
from langchain_community.llms import Ollama as LangchainOllama
from config import PROMPT_TEMPLATE

class Ollama:
    """
    Wrapper around LangChain's Ollama LLM.
    Generates answers based on provided context and user query.
    """

    def __init__(self, model="llama-3.2-3b-it"):
        """
        Initialize the LLM with the specified Ollama model.
        """
        self.llm = LangchainOllama(model=model)

    def generate(self, context: str, question: str) -> str:
        """
        Generate an answer for the given question using the provided context.

        Args:
            context (str): Relevant context text (from chunks)
            question (str): User question/query

        Returns:
            str: Generated answer
        """
        # Build prompt using your template
        prompt = PROMPT_TEMPLATE.format(context=context, query=question)
        print("Prompt sent to LLM:\n", prompt)

        # Call the LLM
        answer = self.llm.invoke(prompt)

        return answer.strip()
