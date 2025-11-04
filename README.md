# Long Function Call Project

## Overview
This project is designed to process documents using the Haystack library for text processing and OpenAI's GPT models for natural language understanding. It converts files into a processed document format, stores them in a FAISSDocumentStore for quick retrieval, and uses an OpenAI model to extract structured data from the documents.

## Setup
To run this project, you will need Python 3.6 or higher. Clone the repository to your local machine and navigate to the cloned directory.

### Dependencies
- Haystack
- FAISSDocumentStore (part of the Haystack ecosystem)
- OpenAI's Python library
- Pandas
- SQLAlchemy
- PyYAML

### Configuration
The application uses Streamlit for the UI and requires an OpenAI API key. You can enter the API key directly in the web interface sidebar when you run the application.

### Installation
Install the required Python packages using the following command:

```sh
pip install -r requirements.txt
```

This will install all the necessary libraries, including those needed for Haystack and OpenAI.

### Running the Application
To run the Streamlit application, use the following command:

```sh
streamlit run scr/app.py
```

This will:
1. Start a web interface where you can enter your OpenAI API key
2. Process documents from the `knowledge_base` directory
3. Create a vector store for efficient document retrieval
4. Allow you to query fund information using natural language
5. Extract structured data using OpenAI's function calling API

## Functionality
The application carries out the following main processes:
- Accepts OpenAI API key through the web interface
- Pre-processes documents to convert them into a format suitable for Haystack's document store
- Creates a FAISS vector store for efficient document retrieval
- Uses OpenAI's GPT-4 model with function calling to extract structured information from the documents
- Updates a pandas DataFrame with the extracted fund information
- Displays results in an interactive web interface

## Recent Improvements
- ✅ Fixed hardcoded Windows paths to use cross-platform Path objects
- ✅ Updated to use latest OpenAI API (v1.0+) with proper function calling
- ✅ Added comprehensive type hints throughout the codebase
- ✅ Added docstrings to all public functions
- ✅ Improved error handling and logging
- ✅ Created requirements.txt for easier installation

## How to Contribute
Contributions are welcome! If you have suggestions or improvements, please fork the repository and submit a pull request.

## License
Specify your project's license here, if applicable.

For more information on how to use the project or contribute, please refer to the individual script files and comments within the code.
