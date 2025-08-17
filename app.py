import streamlit as st
import json
from llm import client, deployment
from prompt import get_style_prompt, STYLE_TYPES
from validate import validate_output

# Initialize session state for storing results
if 'results' not in st.session_state:
    st.session_state.results = []

# Streamlit app title
st.title("Style Changing AI App")

# User input for text
st.subheader("Input Text")
text_input = st.text_area("Enter your text or paste JSON with chapters:", height=200)

# Style selection
st.subheader("Select Style")
style_options = list(STYLE_TYPES.keys())
selected_style = st.selectbox("Choose a style for rewriting:", style_options)

# Threshold for semantic similarity
st.subheader("Validation Settings")
threshold = st.slider("Semantic similarity threshold:", 0.0, 1.0, 0.8, 0.01)

# Button to process the text
if st.button("Rewrite Text"):
    if text_input:
        try:
            # Try to parse as JSON first
            input_data = json.loads(text_input)
        except json.JSONDecodeError:
            # If not JSON, create a simple structure with one chapter
            input_data = {
                "chapters": [
                    {
                        "title": "User Input",
                        "text": text_input
                    }
                ]
            }

        # Get the prompt for the selected style
        prompt = get_style_prompt(selected_style)

        if prompt:
            # Prepare the input text for the LLM
            input_text = json.dumps(input_data, indent=2)

            try:
                # Call the LLM to rewrite the text
                response = client.chat.completions.create(
                    messages=[
                        {
                            "role": "system",
                            "content": prompt,
                        },
                        {
                            "role": "user",
                            "content": input_text,
                        }
                    ],
                    max_completion_tokens=13107,
                    temperature=1.0,
                    top_p=1.0,
                    frequency_penalty=0.0,
                    presence_penalty=0.0,
                    model=deployment
                )

                rewritten_text = response.choices[0].message.content.strip()

                try:
                    # Try to parse the rewritten text as JSON
                    rewritten_data = json.loads(rewritten_text)

                    # Validate the output
                    validation_result = validate_output(input_data, rewritten_data, threshold)

                    # Store results in session state
                    st.session_state.results.append({
                        "original": input_data,
                        "rewritten": rewritten_data,
                        "validation": validation_result
                    })

                    # Display results
                    if validation_result["structure_valid"] and validation_result["semantic_valid"]:
                        st.success("Text successfully rewritten and validated!")
                        st.json(rewritten_data)
                    else:
                        st.warning("Validation failed. Please check the results below for details.")
                        st.json(rewritten_data)

                        if not validation_result["structure_valid"]:
                            st.error(f"Structure validation error: {validation_result.get('structure_error', 'Unknown error')}")

                        if not validation_result["semantic_valid"]:
                            st.error("Semantic similarity below threshold for one or more chapters:")
                            for result in validation_result["semantic_results"]:
                                chapter_num = result["chapter"]
                                similarity = result["result"]["similarity_score"]
                                is_valid = result["result"]["is_valid"]
                                if not is_valid:
                                    st.write(f"Chapter {chapter_num}: Similarity score {similarity:.4f} (threshold: {threshold})")
                except json.JSONDecodeError:
                    # If rewritten text is not valid JSON, show it as is
                    st.error("The AI response is not in valid JSON format:")
                    st.text(rewritten_text)
            except Exception as e:
                st.error(f"Error calling LLM: {str(e)}")
        else:
            st.error("Invalid style selected")
    else:
        st.warning("Please enter some text to rewrite")

# Display previous results
if st.session_state.results:
    st.subheader("Previous Results")
    for i, result in enumerate(st.session_state.results):
        with st.expander(f"Result {i+1}"):
            st.write("Original Text:")
            st.json(result["original"])
            st.write("Rewritten Text:")
            st.json(result["rewritten"])
            st.write("Validation Results:")
            st.json(result["validation"])
