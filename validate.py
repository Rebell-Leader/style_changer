import json
from sentence_transformers import SentenceTransformer
import numpy as np

# Initialize the sentence transformer model
# Using a smaller, faster model that still offers good quality
model = SentenceTransformer("all-MiniLM-L6-v2")

def validate_semantic_similarity(original_text, rewritten_text, threshold=0.8):
    """
    Validate semantic similarity between original and rewritten text using cosine similarity.

    Args:
        original_text (str): The original text
        rewritten_text (str): The rewritten text
        threshold (float): The minimum similarity threshold (default: 0.8)

    Returns:
        dict: A dictionary containing similarity score and validation result
    """
    try:
        # Encode both texts
        embeddings = model.encode([original_text, rewritten_text])

        # Calculate cosine similarity
        similarity_score = float(model.similarity(embeddings[0], embeddings[1]))

        # Check if similarity is above threshold
        is_valid = similarity_score >= threshold

        return {
            "similarity_score": similarity_score,
            "is_valid": is_valid,
            "threshold": threshold
        }
    except Exception as e:
        return {
            "similarity_score": 0.0,
            "is_valid": False,
            "threshold": threshold,
            "error": str(e)
        }

def validate_chapter_structure(original_data, rewritten_data):
    """
    Validate that the chapter structure is preserved between original and rewritten data.

    Args:
        original_data (dict): The original JSON data with chapters
        rewritten_data (dict): The rewritten JSON data with chapters

    Returns:
        dict: A dictionary containing validation result and any issues found
    """
    try:
        # Check if both data have chapters
        if "chapters" not in original_data or "chapters" not in rewritten_data:
            return {
                "is_valid": False,
                "error": "Missing chapters in data structure"
            }

        original_chapters = original_data["chapters"]
        rewritten_chapters = rewritten_data["chapters"]

        # Check if number of chapters is the same
        if len(original_chapters) != len(rewritten_chapters):
            return {
                "is_valid": False,
                "error": f"Chapter count mismatch: original has {len(original_chapters)}, rewritten has {len(rewritten_chapters)}"
            }

        # Check if each chapter has title and text
        for i, (orig_chapter, rewritten_chapter) in enumerate(zip(original_chapters, rewritten_chapters)):
            if "title" not in orig_chapter or "text" not in orig_chapter:
                return {
                    "is_valid": False,
                    "error": f"Original chapter {i} missing title or text"
                }

            if "title" not in rewritten_chapter or "text" not in rewritten_chapter:
                return {
                    "is_valid": False,
                    "error": f"Rewritten chapter {i} missing title or text"
                }

        return {
            "is_valid": True,
            "message": "Chapter structure is preserved"
        }
    except Exception as e:
        return {
            "is_valid": False,
            "error": str(e)
        }

def validate_output(original_data, rewritten_data, threshold=0.8):
    """
    Main validation function that checks both semantic similarity and chapter structure.

    Args:
        original_data (dict): The original JSON data with chapters
        rewritten_data (dict): The rewritten JSON data with chapters
        threshold (float): The minimum similarity threshold (default: 0.8)

    Returns:
        dict: A dictionary containing validation results for both checks
    """
    # Validate chapter structure
    structure_validation = validate_chapter_structure(original_data, rewritten_data)

    # If structure validation fails, return early
    if not structure_validation["is_valid"]:
        return {
            "structure_valid": False,
            "semantic_valid": False,
            "structure_error": structure_validation["error"],
            "rewritten_data": rewritten_data
        }

    # Validate semantic similarity for each chapter
    semantic_results = []
    all_semantic_valid = True

    for i, (orig_chapter, rewritten_chapter) in enumerate(zip(original_data["chapters"], rewritten_data["chapters"])):
        original_text = f"{orig_chapter['title']} {orig_chapter['text']}"
        rewritten_text = f"{rewritten_chapter['title']} {rewritten_chapter['text']}"

        semantic_result = validate_semantic_similarity(original_text, rewritten_text, threshold)
        semantic_results.append({
            "chapter": i,
            "result": semantic_result
        })

        if not semantic_result["is_valid"]:
            all_semantic_valid = False

    return {
        "structure_valid": True,
        "semantic_valid": all_semantic_valid,
        "semantic_results": semantic_results,
        "rewritten_data": rewritten_data
    }
