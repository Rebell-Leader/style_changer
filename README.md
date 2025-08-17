# Style Changing AI App

This application allows users to rewrite text in different styles while preserving the original information and meaning. The app uses AI to transform text according to selected style guidelines and includes a validation module to ensure the rewritten text maintains semantic similarity and structural integrity.

## Features

- Rewrite text in multiple styles (neutral, simple, formal, casual, technical, creative, direct)
- Preserve original information and meaning
- Validate rewritten text for:
  - Semantic similarity using embeddings
  - Structural integrity (per-chapter structure)
- Support for both plain text and JSON input with chapter-based text structure
- Streamlit web interface with history tracking

## Tech Stack

- **OpenAI API**: For AI-powered text rewriting
- **Streamlit**: For creating the web-based user interface
- **Sentence Transformers**: For measuring semantic similarity between original and rewritten text
- **Python-dotenv**: For environment variable management

## How It Works

1. User inputs text or pastes JSON with text organized in chapters
2. User selects a style for rewriting from the available options
3. User sets a semantic similarity threshold (default is 0.8)
4. AI rewrites the text while preserving information
5. Validator checks:
   - That per-chapter structure is preserved
   - Semantic similarity between original and rewritten text (using cosine similarity with the specified threshold)
6. If validation passes, the result is returned to the user
7. If validation fails, the app returns the original and rewritten text along with similarity scores for debugging

## Project Structure

- `app.py`: Main entrypoint with Streamlit UI
- `llm.py`: LLM client configuration for Azure OpenAI
- `prompt.py`: Prompt engineering for style transformation with few-shot examples
- `validate.py`: Validation module for semantic and structural checks
- `.env`: Environment variables (API keys)
- `example.env`: Template for environment variables
- `requirements.txt`: Python dependencies
- `README.md`: Project documentation

## Setup

1. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv style-change-env
   source style-change-env/bin/activate  # On Windows: style-change-env\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   - Copy `example.env` to `.env`:
     ```bash
     cp example.env .env
     ```
   - Edit `.env` and replace `your_api_key_here` with your actual Azure OpenAI API key:
     ```
     OPENAI_API_KEY=your_actual_api_key
     ```

## Usage

### Running the Application

```bash
streamlit run app.py
```

The application will be available at http://localhost:8501

### Changing Styles

1. **For plain text input**:
   - Enter your text in the text area
   - Select a style from the dropdown (neutral, simple, formal, casual, technical, creative, direct)
   - Adjust the semantic similarity threshold if needed (default is 0.8)
   - Click "Rewrite Text"

2. **For JSON chapter input**:
   - Paste JSON with the following structure:
     ```json
     {
       "chapters": [
         {
           "title": "Chapter Title",
           "text": "Chapter content..."
         },
         {
           "title": "Another Chapter Title",
           "text": "Another chapter content..."
         }
       ]
     }
     ```
   - Select a style from the dropdown (neutral, simple, formal, casual, technical, creative, direct)
   - Adjust the semantic similarity threshold if needed
   - Click "Rewrite Text"

### Running Tests

To verify the validation module works correctly:

```bash
python test_validate.py
```

This will run tests for semantic similarity and structural validation.

## Possible Problems and Solutions

1. **API Key Issues**:
   - Problem: "Error calling LLM" or authentication errors
   - Solution: Ensure your Azure OpenAI API key is correctly set in `.env` file

2. **Validation Failures**:
   - Problem: "Validation failed" warnings
   - Solution:
     - Check if the chapter structure is preserved in the AI output
     - Adjust the semantic similarity threshold if needed
     - Review the few-shot examples in `prompt.py` to ensure they're representative of your desired output

3. **Model Download Issues**:
   - Problem: Long delays when running validation for the first time
   - Solution: The sentence transformer model is being downloaded. This is a one-time operation. Subsequent runs will be faster.

4. **JSON Parsing Errors**:
   - Problem: "The AI response is not in valid JSON format"
   - Solution:
     - Check if your input JSON is properly formatted
     - The AI might not have followed the output guidelines exactly
     - Try adjusting the style or threshold settings

5. **Streamlit Not Found**:
   - Problem: "streamlit: command not found"
   - Solution: Ensure you've installed the dependencies with `pip install -r requirements.txt`
