import json
from prompt import get_style_prompt
from validate import validate_output

# Test data for direct style
original_data = {
    "chapters": [
        {
            "title": "Introduction to Data Protection",
            "text": "Data protection encompasses all measures designed to safeguard personal and sensitive information from unauthorized access, misuse, or loss. It ensures compliance with legal regulations such as the GDPR and builds trust with customers, employees, and partners. A strong approach to data protection not only prevents legal consequences but also strengthens an organization's reputation and operational resilience."
        }
    ]
}

# Direct style version of the same content
direct_style_data = {
    "chapters": [
        {
            "title": "Introduction to Data Protection",
            "text": "You are responsible for protecting personal and sensitive information in your work. Data protection is not just about rules—it's about keeping customer, employee, and business information safe. Follow the laws, like the GDPR, and handle data carefully so you maintain trust and avoid legal trouble."
        }
    ]
}

def test_direct_style_prompt():
    """Test that the direct style prompt is generated correctly"""
    prompt = get_style_prompt("direct")
    print("Direct Style Prompt Test:")
    if prompt:
        print("✓ Prompt generated successfully")
        print(f"Prompt length: {len(prompt)} characters")
        # Check if prompt contains key elements
        if "direct, action-oriented tone" in prompt:
            print("✓ Contains correct style description")
        else:
            print("✗ Missing style description")

        if "direct" in prompt.lower():
            print("✓ Contains direct style guidelines")
        else:
            print("✗ Missing direct style guidelines")

        if "You are responsible for protecting personal and sensitive information" in prompt:
            print("✓ Contains direct style examples")
        else:
            print("✗ Missing direct style examples")
    else:
        print("✗ Failed to generate prompt")
    print()

def test_direct_style_validation():
    """Test that the direct style content passes validation"""
    result = validate_output(original_data, direct_style_data, threshold=0.7)
    print("Direct Style Validation Test:")
    print(f"Structure Valid: {result['structure_valid']}")
    print(f"Semantic Valid: {result['semantic_valid']}")

    if result['structure_valid'] and result['semantic_valid']:
        print("✓ Direct style content passed validation")
    else:
        print("✗ Direct style content failed validation")
        if not result['structure_valid']:
            print(f"Structure error: {result.get('structure_error', 'Unknown')}")
        if not result['semantic_valid'] and 'semantic_results' in result:
            for res in result['semantic_results']:
                chapter_num = res["chapter"]
                similarity = res["result"]["similarity_score"]
                is_valid = res["result"]["is_valid"]
                print(f"Chapter {chapter_num}: Similarity score {similarity:.4f}, Valid: {is_valid}")
    print()

if __name__ == "__main__":
    print("Running direct style tests...\n")
    test_direct_style_prompt()
    test_direct_style_validation()
    print("All direct style tests completed.")
