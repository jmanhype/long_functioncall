from haystack import Pipeline
from haystack.nodes import EmbeddingRetriever
from function_call import OpenAIFunctionCall

def create_pipeline(retriever: EmbeddingRetriever, API_KEY: str) -> Pipeline:
    """
    Create a Haystack pipeline with retriever and OpenAI function calling.

    Args:
        retriever: Configured embedding retriever for document retrieval
        API_KEY: OpenAI API key for function calling

    Returns:
        Configured Haystack Pipeline instance
    """
    p = Pipeline()
    p.add_node(component=retriever, name="retriever", inputs=["Query"])
    p.add_node(component=OpenAIFunctionCall(API_KEY), name="OpenAIFunctionCall", inputs=["retriever"])
    return p