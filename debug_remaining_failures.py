"""
Debug the remaining test failures
"""

from token_recognition import TokenRecognizer

def debug_compound_operators():
    recognizer = TokenRecognizer()
    
    test_input = "+= -= *= /= ++ -- && || << >>"
    tokens = recognizer.tokenize(test_input)
    
    print("=== COMPOUND OPERATORS TEST ===")
    print(f"Input: '{test_input}'")
    print(f"Tokens: {[token.value for token in tokens]}")
    print(f"Types: {[token.type.value for token in tokens]}")
    print(f"Expected: 10 tokens, Got: {len(tokens)}")
    print()

def debug_loop_statement():
    recognizer = TokenRecognizer()
    
    test_input = "while (count <= 100) { sum += count; count++; }"
    tokens = recognizer.tokenize(test_input)
    
    print("=== LOOP STATEMENT TEST ===")
    print(f"Input: '{test_input}'")
    print(f"Tokens: {[token.value for token in tokens]}")
    print(f"Types: {[token.type.value for token in tokens]}")
    print(f"Expected: 15 tokens, Got: {len(tokens)}")
    print()

def debug_unknown_tokens():
    recognizer = TokenRecognizer()
    
    test_input = "@ $ % ^ &"
    tokens = recognizer.tokenize(test_input)
    
    print("=== UNKNOWN TOKENS TEST ===")
    print(f"Input: '{test_input}'")
    print(f"Tokens: {[token.value for token in tokens]}")
    print(f"Types: {[token.type.value for token in tokens]}")
    print()

if __name__ == "__main__":
    debug_compound_operators()
    debug_loop_statement()
    debug_unknown_tokens()
