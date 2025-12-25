import argparse
import sys
from rag_engine import RAGEngine

class KnowledgeRetrievalAgent:
    def __init__(self):
        self.rag = RAGEngine()
        self.rag.ingest_documents()

    def analyze_case(self, claim_type, state, priority):
        """
        Constructs a search query based on case context.
        """
        # Simple query construction logic
        query = f"{claim_type} regulations in {state} {priority} priority"
        if "flood" in claim_type.lower():
             query += " water damage coverage waiting period"
        return query

    def generate_response(self, context_docs, case_metadata):
        """
        Generates the final output.
        In a real scenario, this would call an LLM.
        Here, we proceed with a deterministic template using the retrieved docs.
        """
        print("\n--- GENERATING RESPONSE ---\n")
        
        relevant_points = []
        citations = []

        for doc in context_docs:
            content = doc['content']
            source = doc['metadata']['source']
            page = doc['metadata']['page']
            
            # Simple content extraction (Heuristic for the demo)
            lines = content.strip().split('\n')
            
            # Try to find relevant sections for the summary
            summary_point = None
            if "mandatory" in content.lower():
                summary_point = "Flood insurance is mandatory for Zone A properties (High Risk)."
            elif "waiting period" in content.lower():
                if "transaction exception" in content.lower():
                     summary_point = "Waive 30-day waiting period for loan transactions (purchase/refinance)."
                else:
                     summary_point = "Standard waiting period is 30 days."
            elif "15 minutes" in content.lower():
                summary_point = "High priority cases require acknowledgment within 15 minutes."

            if summary_point:
                relevant_points.append(summary_point)
                
            # Create citation
            citations.append(f"{source} | Page {page}")

        # Remove duplicates
        relevant_points = list(set(relevant_points))
        citations = list(set(citations))

        # Output Formatting
        print(f"Case Context: {case_metadata}\n")
        
        print("### Relevant Policy Summary")
        if not relevant_points:
             print("- No specific policies found in the current knowledge base.")
        for point in relevant_points:
            print(f"- {point}")
            
        print("\n### Actionable Guidance")
        if case_metadata.get('priority') == 'High':
            print("- Acknowledge this case immediately (SLA: 15 mins).")
            print("- Check if this claim is related to a new loan to apply the waiting period exception.")
        else:
            print("- Review standard coverage limits.")

        print("\n### Citations")
        for cit in citations:
            print(f"- {cit}")

def main():
    parser = argparse.ArgumentParser(description="Just-in-Time Knowledge Retrieval Agent")
    parser.add_argument("--claim_type", type=str, required=True, help="Type of claim (e.g., Flood)")
    parser.add_argument("--state", type=str, required=True, help="State (e.g., Florida)")
    parser.add_argument("--priority", type=str, required=True, help="Priority (e.g., High)")

    args = parser.parse_args()

    agent = KnowledgeRetrievalAgent()
    
    # 1. Analyze
    query = agent.analyze_case(args.claim_type, args.state, args.priority)
    print(f"[Internal] Generated Query: {query}")

    # 2. Retrieve
    # Retrieve a bit more to ensure coverage
    docs = agent.rag.search(query, n_results=5)
    
    # 3. Generate
    metadata = vars(args)
    agent.generate_response(docs, metadata)

if __name__ == "__main__":
    main()
