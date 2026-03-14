"""
Debug script to understand test failures
"""

from token_recognition import TokenRecognizer

def debug_tokens():
    recognizer = TokenRecognizer()
    
    # Test case 1: operators
    print("=== OPERATORS TEST ===")
    test_input = "+ - * / = == != < > <= >="
    tokens = recognizer.tokenize(test_input)
    print(f"Input: '{test_input}'")
    print(f"Tokens: {[token.value for token in tokens]}")
    print(f"Types: {[token.type.value for token in tokens]}")
    print(f"Expected: 10 tokens, Got: {len(tokens)}")
    print()
    
    # Test case 2: compound operators
    print("=== COMPOUND OPERATORS TEST ===")
    test_input = "+= -= *= /= ++ -- && || << >>"
    tokens = recognizer.tokenize(test_input)
    print(f"Input: '{test_input}'")
    print(f"Tokens: {[token.value for token in tokens]}")
    print(f"Types: {[token.type.value for token in tokens]}")
    print(f"Expected: 9 tokens, Got: {len(tokens)}")
    print()
    
    # Test case 3: loop statement
    print("=== LOOP STATEMENT TEST ===")
    test_input = "while (count <= 100) { sum += count; count++; }"
    tokens = recognizer.tokenize(test_input)
    print(f"Input: '{test_input}'")
    print(f"Tokens: {[token.value for token in tokens]}")
    print(f"Types: {[token.type.value for token in tokens]}")
    print(f"Expected: 14 tokens, Got: {len(tokens)}")
    print()
    
    # Test case 4: unknown tokens
    print("=== UNKNOWN TOKENS TEST ===")
    test_input = "@ $ % ^ &"
    tokens = recognizer.tokenize(test_input)
    print(f"Input: '{test_input}'")
    print(f"Tokens: {[token.value for token in tokens]}")
    print(f"Types: {[token.type.value for token in tokens]}")
    print()

if __name__ == "__main__":
    debug_tokens()
