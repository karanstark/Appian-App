from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM
import torch

class LLMEngine:
    def __init__(self, model_name="google/flan-t5-small"):
        self.model_name = model_name
        self.pipeline = None
        self.tokenizer = None
        self.model = None

    def load_model(self):
        """Loads the model. This might take time on first run."""
        try:
            print(f"Loading model {self.model_name}...")
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self.model = AutoModelForSeq2SeqLM.from_pretrained(self.model_name)
            self.pipeline = pipeline(
                "text2text-generation", 
                model=self.model, 
                tokenizer=self.tokenizer,
                max_length=512
            )
            print("Model loaded successfully.")
            return True
        except Exception as e:
            print(f"Failed to load model: {e}")
            return False

    def generate(self, query: str, context: str) -> str:
        """Generates a response using the context."""
        if not self.pipeline:
             # Fallback if model isn't loaded
             return "Model not loaded. Using fallback logic."
        
        prompt = f"""
Answer the question based on the context below.
Context: {context}
Question: {query}
Answer:"""
        
        output = self.pipeline(prompt)
        return output[0]['generated_text']

if __name__ == "__main__":
    llm = LLMEngine()
    if llm.load_model():
        print(llm.generate("What is the waiting period?", "The waiting period is 30 days usually."))
