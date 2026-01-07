from llm.base import LLM

class LocalLLM(LLM):
    def generate(self, prompt: str) -> str:
        # Example placeholder
        return "Local LLM response to: " + prompt[-200:]
