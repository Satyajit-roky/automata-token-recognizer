"""
Debug the complex expression tokenization
"""

from token_recognition import TokenRecognizer

def debug_complex():
    recognizer = TokenRecognizer()
    
    test_input = "float result = 3.14 + 2.5 * (x - y);"
    tokens = recognizer.tokenize(test_input)
    
    print(f"Input: '{test_input}'")
    print(f"Number of tokens: {len(tokens)}")
    print()
    
    for i, token in enumerate(tokens):
        print(f"{i+1:2d}. '{token.value}' -> {token.type.value}")
    
    print()
    print("Expected tokens:")
    expected = ["float", "result", "=", "3.14", "+", "2.5", "*", "(", "x", "-", "y", ")", ";"]
    for i, token in enumerate(expected):
        print(f"{i+1:2d}. '{token}'")

if __name__ == "__main__":
    debug_complex()
