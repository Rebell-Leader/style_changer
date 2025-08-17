import json
from validate import validate_semantic_similarity, validate_chapter_structure, validate_output

# Test data
original_data = {
    "chapters": [
        {
            "title": "Introduction to Data Protection",
            "text": "Data protection encompasses all measures designed to safeguard personal and sensitive information from unauthorized access, misuse, or loss. It ensures compliance with legal regulations such as the GDPR and builds trust with customers, employees, and partners. A strong approach to data protection not only prevents legal consequences but also strengthens an organization's reputation and operational resilience."
        }
    ]
}

rewritten_data = {
    "chapters": [
        {
            "title": "Introduction to Data Protection",
            "text": "Data protection involves all steps taken to keep personal and sensitive information safe from unauthorized access, misuse, or loss. It makes sure we follow legal rules like the GDPR and helps build trust with customers, employees, and partners. A good data protection approach prevents legal issues and makes an organization's reputation stronger and operations more resilient."
        }
    ]
}

def test_semantic_similarity():
    """Test the semantic similarity function"""
    original_text = f"{original_data['chapters'][0]['title']} {original_data['chapters'][0]['text']}"
    rewritten_text = f"{rewritten_data['chapters'][0]['title']} {rewritten_data['chapters'][0]['text']}"

    result = validate_semantic_similarity(original_text, rewritten_text, threshold=0.8)
    print("Semantic Similarity Test:")
    print(f"Similarity Score: {result['similarity_score']}")
    print(f"Is Valid: {result['is_valid']}")
    print(f"Threshold: {result['threshold']}")
    print()

def test_chapter_structure():
    """Test the chapter structure validation function"""
    result = validate_chapter_structure(original_data, rewritten_data)
    print("Chapter Structure Validation Test:")
    print(f"Is Valid: {result['is_valid']}")
    if 'message' in result:
        print(f"Message: {result['message']}")
    if 'error' in result:
        print(f"Error: {result['error']}")
    print()

def test_validate_output():
    """Test the main validation function"""
    result = validate_output(original_data, rewritten_data, threshold=0.8)
    print("Main Validation Test:")
    print(f"Structure Valid: {result['structure_valid']}")
    print(f"Semantic Valid: {result['semantic_valid']}")
    if 'structure_error' in result:
        print(f"Structure Error: {result['structure_error']}")
    if 'semantic_results' in result:
        print("Semantic Results:")
        for res in result['semantic_results']:
            print(f"  Chapter {res['chapter']}: Score = {res['result']['similarity_score']:.4f}, Valid = {res['result']['is_valid']}")
    print()

if __name__ == "__main__":
    print("Running validation tests...\n")
    test_semantic_similarity()
    test_chapter_structure()
    test_validate_output()
    print("All tests completed.")
