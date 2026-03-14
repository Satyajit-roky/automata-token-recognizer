"""
Debug the failing tests to understand the actual behavior
"""

from token_recognition import TokenRecognizer

def debug_operators_test():
    recognizer = TokenRecognizer()
    
    test_input = "+ - * / = == != < > <= >="
    tokens = recognizer.tokenize(test_input)
    
    print("=== OPERATORS TEST ===")
    print(f"Input: '{test_input}'")
    print(f"Tokens: {[token.value for token in tokens]}")
    print(f"Types: {[token.type.value for token in tokens]}")
    print(f"Expected: 11 tokens, Got: {len(tokens)}")
    print()

def debug_special_symbols_test():
    recognizer = TokenRecognizer()
    
    test_input = "; , ( ) { } [ ] : ?"
    tokens = recognizer.tokenize(test_input)
    
    print("=== SPECIAL SYMBOLS TEST ===")
    print(f"Input: '{test_input}'")
    print(f"Tokens: {[token.value for token in tokens]}")
    print(f"Types: {[token.type.value for token in tokens]}")
    print(f"Expected: 10 tokens, Got: {len(tokens)}")
    print()

def debug_unknown_tokens_test():
    recognizer = TokenRecognizer()
    
    test_input = "@ $ % ^ &"
    tokens = recognizer.tokenize(test_input)
    
    print("=== UNKNOWN TOKENS TEST ===")
    print(f"Input: '{test_input}'")
    print(f"Tokens: {[token.value for token in tokens]}")
    print(f"Types: {[token.type.value for token in tokens]}")
    print()

if __name__ == "__main__":
    debug_operators_test()
    debug_special_symbols_test()
    debug_unknown_tokens_test()
