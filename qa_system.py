"""
Question-answering system using embeddings and similarity search.
"""
from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List, Tuple
import re


class QASystem:
    def __init__(self):
        """Initialize the QA system with a sentence transformer model."""
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.document_text = ""
        self.document_embeddings = None
        self.chunks = []
        
    def load_document(self, text: str, chunk_size: int = 500, chunk_overlap: int = 50):
        """
        Load and process document text into chunks with embeddings.
        
        Args:
            text: The document text to process
            chunk_size: Size of each text chunk
            chunk_overlap: Overlap between chunks
        """
        self.document_text = text
        
        # Split text into chunks
        self.chunks = self._split_into_chunks(text, chunk_size, chunk_overlap)
        
        # Generate embeddings for each chunk
        if self.chunks:
            self.document_embeddings = self.model.encode(
                self.chunks, 
                show_progress_bar=False
            )
        else:
            self.document_embeddings = None
    
    def _split_into_chunks(self, text: str, chunk_size: int, chunk_overlap: int) -> List[str]:
        """
        Split text into overlapping chunks.
        
        Args:
            text: Text to split
            chunk_size: Size of each chunk
            chunk_overlap: Overlap between chunks
            
        Returns:
            List of text chunks
        """
        if not text:
            return []
        
        # Split by sentences first for better chunking
        sentences = re.split(r'(?<=[.!?])\s+', text)
        chunks = []
        current_chunk = []
        current_length = 0
        
        for sentence in sentences:
            sentence_length = len(sentence)
            
            if current_length + sentence_length > chunk_size and current_chunk:
                # Save current chunk
                chunks.append(' '.join(current_chunk))
                
                # Start new chunk with overlap
                overlap_text = ' '.join(current_chunk[-chunk_overlap//20:]) if chunk_overlap > 0 else ""
                current_chunk = [overlap_text, sentence] if overlap_text else [sentence]
                current_length = len(' '.join(current_chunk))
            else:
                current_chunk.append(sentence)
                current_length += sentence_length + 1
        
        # Add the last chunk
        if current_chunk:
            chunks.append(' '.join(current_chunk))
        
        return chunks
    
    def answer_question(self, question: str, top_k: int = 3) -> Tuple[str, List[str]]:
        """
        Answer a question based on the loaded document.
        
        Args:
            question: The question to answer
            top_k: Number of top chunks to retrieve
            
        Returns:
            Tuple of (answer, list of relevant chunks)
        """
        if not self.document_text or not self.chunks:
            return "No document loaded. Please upload a document first.", []
        
        if not question.strip():
            return "Please enter a question.", []
        
        # Generate embedding for the question
        question_embedding = self.model.encode([question], show_progress_bar=False)[0]
        
        # Calculate cosine similarity with all chunks
        similarities = np.dot(self.document_embeddings, question_embedding) / (
            np.linalg.norm(self.document_embeddings, axis=1) * np.linalg.norm(question_embedding)
        )
        
        # Get top-k most similar chunks
        top_indices = np.argsort(similarities)[-top_k:][::-1]
        top_chunks = [self.chunks[i] for i in top_indices]
        top_similarities = similarities[top_indices]
        
        # Generate answer by combining top chunks
        context = "\n\n".join(top_chunks)
        
        # Simple answer generation: return the most relevant chunk(s)
        # For a more sophisticated approach, you could use an LLM here
        answer = self._generate_answer(question, context, top_chunks[0])
        
        return answer, top_chunks
    
    def _generate_answer(self, question: str, context: str, best_chunk: str) -> str:
        """
        Generate an answer from the context.
        This is a simple implementation. For better results, integrate with an LLM API.
        
        Args:
            question: The question
            context: Relevant context chunks
            best_chunk: The most relevant chunk
            
        Returns:
            Generated answer
        """
        # Simple extraction-based answer
        # For production, consider using OpenAI API, Anthropic, or local LLM
        
        # Try to find a direct answer in the best chunk
        question_lower = question.lower()
        
        # If question asks for a definition or "what is"
        if any(word in question_lower for word in ["what is", "what are", "define", "definition"]):
            # Return the first sentence or two from the best chunk
            sentences = re.split(r'(?<=[.!?])\s+', best_chunk)
            if sentences:
                return sentences[0] + (" " + sentences[1] if len(sentences) > 1 else "")
        
        # If question asks "who", "when", "where"
        if any(word in question_lower for word in ["who", "when", "where"]):
            sentences = re.split(r'(?<=[.!?])\s+', best_chunk)
            for sentence in sentences:
                if any(word in sentence.lower() for word in question_lower.split()):
                    return sentence
            return sentences[0] if sentences else best_chunk[:200]
        
        # Default: return the most relevant chunk (truncated if too long)
        if len(best_chunk) > 500:
            return best_chunk[:500] + "..."
        return best_chunk

