"""
Debug the loop statement tokenization
"""

from token_recognition import TokenRecognizer

def debug_loop():
    recognizer = TokenRecognizer()
    
    test_input = "while (count <= 100) { sum += count; count++; }"
    tokens = recognizer.tokenize(test_input)
    
    print(f"Input: '{test_input}'")
    print(f"Number of tokens: {len(tokens)}")
    print()
    
    for i, token in enumerate(tokens):
        print(f"{i+1:2d}. '{token.value}' -> {token.type.value}")
    
    print()
    print("Expected tokens:")
    expected = ["while", "(", "count", "<=", "100", ")", "{", "sum", "+=", "count", ";", "count", "++", ";", "}"]
    for i, token in enumerate(expected):
        print(f"{i+1:2d}. '{token}'")

if __name__ == "__main__":
    debug_loop()
