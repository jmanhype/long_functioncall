from openai import OpenAI
from haystack.nodes.base import BaseComponent
from typing import List, Dict, Tuple, Any
import json
import logging

logger = logging.getLogger(__name__)

class OpenAIFunctionCall(BaseComponent):
    outgoing_edges = 1
    def __init__(self, API_KEY: str):
        self.API_KEY = API_KEY
        self.client = OpenAI(api_key=API_KEY)

    def run(self, documents: List[str]) -> Tuple[Dict[str, Any], str]:
        """
        Extract structured information from documents using OpenAI function calling.

        Args:
            documents: List of document objects with content attribute

        Returns:
            Tuple of (extracted_data_dict, output_edge_name)
        """
        try:
            document_content_list = [doc.content for doc in documents]
            logger.info(f"Extracted content from {len(documents)} documents")
            document_content = " ".join(document_content_list)
        except Exception as e:
            logger.error(f"Error extracting content from documents: {e}")
            raise ValueError(f"Failed to extract document content: {e}")
        functions = [
            {
                "name": "update_dataframe",
                "description": "write the fund details to a dataframe",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "Product_reference_num": {
                            "type": "string",
                            "description": "The FCA product reference number which will be six or seven digits"
                        },
                        "investment_objective": {
                            "type": "string",
                            "description": "You should return the investment objective of the fund. This is likely to be something like this: The Fund aims to grow your investment over t – t + delta t years"
                        },
                        "investment_policy": {
                            "type": "string",
                            "description": "Return a summary of the fund's investment policy, you will summarise the main points. Maximum 250 words."
                        },
                        "investment_strategy": {
                            "type": "string",
                            "description": "Return a summary of the fund's investment strategy, you will summarise the main points. Maximum 250 words."
                        },
                        "ESG": {
                            "type": "string",
                            "description": "Return either True, or False. True if the fund is an ESG fund, False otherwise."
                        },
                        "fund_name": {
                            "type": "string",
                            "description": "Return the name of the fund"
                        },
                    },
                },
                "required": ["Product_reference_num", 
                             "investment_objective", 
                             "investment_policy",
                             "investment_strategy",
                             "ESG",
                             "fund_name"]
            }
        ]
        
        # Use the new OpenAI client API
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "system", "content": document_content}],
                tools=[{"type": "function", "function": functions[0]}],
                tool_choice="auto",
            )
        except Exception as e:
            logger.error(f"OpenAI API call failed: {e}")
            raise RuntimeError(f"Failed to call OpenAI API: {e}")

        # Extract function call arguments from the new response format
        try:
            tool_call = response.choices[0].message.tool_calls[0]
            function_call_args = json.loads(tool_call.function.arguments)
            logger.info("Successfully extracted structured data from document")
        except (IndexError, KeyError, json.JSONDecodeError) as e:
            logger.error(f"Failed to parse OpenAI response: {e}")
            raise ValueError(f"Failed to extract function call arguments: {e}")

        return function_call_args, "output_1"

    def run_batch(self, documents: List[str]):
        # You can either process multiple documents in a batch here or simply loop over the run method
        results = []
        for document_content in document_content:
            result, _ = self.run(document_content)
            results.append(result)
        return results, "output_1"