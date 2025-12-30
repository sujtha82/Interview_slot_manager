import numpy as np
from sentence_transformers import SentenceTransformer
from vector_memory import FAISSMemory
from slots import book_slot, get_available_slots

class Evaluator:
    def __init__(self):
        self.faiss_memory = FAISSMemory()
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def add_memory(self, interactions):
        """Add simulated past interactions into FAISS"""
        for text in interactions:
            self.faiss_memory.add_memory(text)

    def test_retrieval_accuracy(self, queries, ground_truth):
        """Check how many retrieved results match relevant context"""
        correct = 0
        for q, truth in zip(queries, ground_truth):
            results = self.faiss_memory.search_memory(q, top_k=2)
            match_found = any(truth.lower() in r.lower() for r in results)
            if match_found:
                correct += 1
        accuracy = correct / len(queries)
        return round(accuracy, 2)

    def test_response_accuracy(self):
        """Simulate slot booking and validate response"""
        book_slot("Alice", "10:00 AM")
        available = get_available_slots()
        success = book_slot("Bob", "10:00 AM")
        if not success:
            correct = 1  # correctly rejected duplicate booking
        else:
            correct = 0
        return correct

def run_evaluation():
    print("Running MCP + FAISS Evaluation...\n")
    evaluator = Evaluator()

    # Simulate adding memory
    past_data = [
        "Alice booked slot 10:00 AM",
        "Bob booked slot 11:00 AM",
        "Charlie booked slot 2:00 PM"
    ]
    evaluator.add_memory(past_data)

    # Test retrieval accuracy
    test_queries = ["Who booked 10:00 AM?", "Who booked 11:00 AM?"]
    ground_truth = ["Alice", "Bob"]
    retrieval_acc = evaluator.test_retrieval_accuracy(test_queries, ground_truth)

    # Test response accuracy
    response_acc = evaluator.test_response_accuracy()

    print(f"🔍 Retrieval Accuracy: {retrieval_acc * 100}%")
    print(f"🤖 Response Accuracy: {response_acc * 100}%")

if __name__ == "__main__":
    run_evaluation()