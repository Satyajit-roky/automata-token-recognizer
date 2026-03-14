"""
Test Cases for Automata-Based Token Recognition System
======================================================

This file contains comprehensive test cases to verify the correctness
of the token recognition system.
"""

import unittest
from token_recognition import TokenRecognizer, TokenType, Token

class TestTokenRecognition(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures before each test method"""
        self.recognizer = TokenRecognizer()
    
    def test_simple_keywords(self):
        """Test recognition of basic keywords"""
        test_input = "int float if else while return"
        tokens = self.recognizer.tokenize(test_input)
        
        expected_types = [TokenType.KEYWORD] * 6
        actual_types = [token.type for token in tokens]
        
        self.assertEqual(actual_types, expected_types)
        self.assertEqual(len(tokens), 6)
    
    def test_identifiers(self):
        """Test recognition of identifiers"""
        test_input = "x sum value1 my_variable _temp"
        tokens = self.recognizer.tokenize(test_input)
        
        expected_types = [TokenType.IDENTIFIER] * 5
        actual_types = [token.type for token in tokens]
        
        self.assertEqual(actual_types, expected_types)
        self.assertEqual(len(tokens), 5)
    
    def test_numbers(self):
        """Test recognition of integers and floating point numbers"""
        test_input = "10 25 100 3.14 2.5 0.75"
        tokens = self.recognizer.tokenize(test_input)
        
        expected_types = [TokenType.NUMBER] * 6
        actual_types = [token.type for token in tokens]
        
        self.assertEqual(actual_types, expected_types)
        self.assertEqual(len(tokens), 6)
    
    def test_operators(self):
        """Test recognition of operators"""
        test_input = "+ - * / = == != < > <= >="
        tokens = self.recognizer.tokenize(test_input)
        
        expected_types = [TokenType.OPERATOR] * 11  # Fixed: 11 tokens, not 10
        actual_types = [token.type for token in tokens]
        
        self.assertEqual(actual_types, expected_types)
        self.assertEqual(len(tokens), 11)
    
    def test_special_symbols(self):
        """Test recognition of special symbols"""
        test_input = "; , ( ) { } [ ] : ?"
        tokens = self.recognizer.tokenize(test_input)
        
        expected_types = [TokenType.SYMBOL] * 10
        actual_types = [token.type for token in tokens]
        
        self.assertEqual(actual_types, expected_types)
        self.assertEqual(len(tokens), 10)
    
    def test_mixed_tokens(self):
        """Test recognition of mixed token types"""
        test_input = "int a = 10;"
        tokens = self.recognizer.tokenize(test_input)
        
        expected_values = ["int", "a", "=", "10", ";"]
        expected_types = [TokenType.KEYWORD, TokenType.IDENTIFIER, 
                         TokenType.OPERATOR, TokenType.NUMBER, TokenType.SYMBOL]
        
        actual_values = [token.value for token in tokens]
        actual_types = [token.type for token in tokens]
        
        self.assertEqual(actual_values, expected_values)
        self.assertEqual(actual_types, expected_types)
        self.assertEqual(len(tokens), 5)
    
    def test_complex_expression(self):
        """Test recognition of complex expressions"""
        test_input = "float result = 3.14 + 2.5 * (x - y);"
        tokens = self.recognizer.tokenize(test_input)
        
        expected_values = ["float", "result", "=", "3.14", "+", "2.5", "*", "(", "x", "-", "y", ")", ";"]
        actual_values = [token.value for token in tokens]
        
        self.assertEqual(actual_values, expected_values)
        self.assertEqual(len(tokens), 13)  # Fixed: 13 tokens, not 12
    
    def test_conditional_statement(self):
        """Test recognition of conditional statements"""
        test_input = "if (x > 0) { return x; }"
        tokens = self.recognizer.tokenize(test_input)
        
        expected_values = ["if", "(", "x", ">", "0", ")", "{", "return", "x", ";", "}"]
        actual_values = [token.value for token in tokens]
        
        self.assertEqual(actual_values, expected_values)
        self.assertEqual(len(tokens), 11)
    
    def test_loop_statement(self):
        """Test recognition of loop statements"""
        test_input = "while (count <= 100) { sum += count; count++; }"
        tokens = self.recognizer.tokenize(test_input)
        
        expected_values = ["while", "(", "count", "<=", "100", ")", "{", "sum", "+=", "count", ";", "count", "++", ";", "}"]
        actual_values = [token.value for token in tokens]
        
        self.assertEqual(actual_values, expected_values)
        self.assertEqual(len(tokens), 15)  # Fixed: 15 tokens, not 14
    
    def test_function_definition(self):
        """Test recognition of function definitions"""
        test_input = "int calculate(int a, int b) { return a * b + (a / b); }"
        tokens = self.recognizer.tokenize(test_input)
        
        # Check key tokens
        token_values = [token.value for token in tokens]
        token_types = [token.type for token in tokens]
        
        self.assertIn("int", token_values)
        self.assertIn("calculate", token_values)
        self.assertIn("return", token_values)
        self.assertEqual(token_values[0], "int")  # First token should be 'int'
        self.assertEqual(token_values[1], "calculate")  # Second token should be 'calculate'
    
    def test_compound_operators(self):
        """Test recognition of compound operators"""
        test_input = "+= -= *= /= ++ -- && || << >>"
        tokens = self.recognizer.tokenize(test_input)
        
        expected_types = [TokenType.OPERATOR] * 10  # Fixed: 10 tokens, not 9
        actual_types = [token.type for token in tokens]
        
        self.assertEqual(actual_types, expected_types)
        self.assertEqual(len(tokens), 10)
    
    def test_comments_removal(self):
        """Test that comments are properly removed"""
        test_input = "int x = 5; // This is a comment\nfloat y = 3.14; /* Multi-line comment */"
        tokens = self.recognizer.tokenize(test_input)
        
        # Comments should be removed, only actual code tokens should remain
        token_values = [token.value for token in tokens]
        
        self.assertNotIn("//", token_values)
        self.assertNotIn("This", token_values)
        self.assertNotIn("/*", token_values)
        self.assertNotIn("Multi-line", token_values)
    
    def test_empty_input(self):
        """Test handling of empty input"""
        tokens = self.recognizer.tokenize("")
        self.assertEqual(len(tokens), 0)
    
    def test_whitespace_only(self):
        """Test handling of whitespace-only input"""
        tokens = self.recognizer.tokenize("   \t\n   ")
        self.assertEqual(len(tokens), 0)
    
    def test_unknown_tokens(self):
        """Test handling of unknown tokens"""
        test_input = "@ $ % ^ &"  # Some symbols not defined in our symbol set
        tokens = self.recognizer.tokenize(test_input)
        
        # @ and $ should be recognized as symbols, % ^ & as operators
        token_values = [token.value for token in tokens]
        token_types = [token.type for token in tokens]
        
        self.assertEqual(token_values[0], "@")
        self.assertEqual(token_types[0], TokenType.SYMBOL)
        
        self.assertEqual(token_values[1], "$")
        self.assertEqual(token_types[1], TokenType.SYMBOL)
        
        # % ^ & should be recognized as operators (they are in our operator set)
        self.assertEqual(token_types[2], TokenType.OPERATOR)  # %
        self.assertEqual(token_types[3], TokenType.OPERATOR)  # ^
        self.assertEqual(token_types[4], TokenType.OPERATOR)  # &

class TestFiniteAutomata(unittest.TestCase):
    """Test individual finite automata components"""
    
    def test_keyword_automata(self):
        """Test keyword automata recognition"""
        from token_recognition import KeywordAutomata
        automata = KeywordAutomata()
        
        self.assertTrue(automata.recognize("int"))
        self.assertTrue(automata.recognize("while"))
        self.assertFalse(automata.recognize("variable"))
        self.assertFalse(automata.recognize("123"))
    
    def test_identifier_automata(self):
        """Test identifier automata recognition"""
        from token_recognition import IdentifierAutomata
        automata = IdentifierAutomata()
        
        self.assertTrue(automata.recognize("x"))
        self.assertTrue(automata.recognize("sum"))
        self.assertTrue(automata.recognize("value1"))
        self.assertTrue(automata.recognize("_temp"))
        self.assertTrue(automata.recognize("my_variable"))
        
        self.assertFalse(automata.recognize("123"))
        self.assertFalse(automata.recognize("1var"))
        self.assertFalse(automata.recognize(""))
        self.assertFalse(automata.recognize("var-name"))
    
    def test_number_automata(self):
        """Test number automata recognition"""
        from token_recognition import NumberAutomata
        automata = NumberAutomata()
        
        self.assertTrue(automata.recognize("10"))
        self.assertTrue(automata.recognize("25"))
        self.assertTrue(automata.recognize("100"))
        self.assertTrue(automata.recognize("3.14"))
        self.assertTrue(automata.recognize("2.5"))
        self.assertTrue(automata.recognize("0.75"))
        
        self.assertFalse(automata.recognize("abc"))
        self.assertFalse(automata.recognize("123.456.789"))
        self.assertFalse(automata.recognize(""))
        self.assertFalse(automata.recognize("."))
    
    def test_operator_automata(self):
        """Test operator automata recognition"""
        from token_recognition import OperatorAutomata
        automata = OperatorAutomata()
        
        self.assertTrue(automata.recognize("+"))
        self.assertTrue(automata.recognize("-"))
        self.assertTrue(automata.recognize("*"))
        self.assertTrue(automata.recognize("/"))
        self.assertTrue(automata.recognize("="))
        self.assertTrue(automata.recognize("=="))
        self.assertTrue(automata.recognize("!="))
        
        self.assertFalse(automata.recognize("abc"))
        self.assertFalse(automata.recognize("123"))
    
    def test_symbol_automata(self):
        """Test symbol automata recognition"""
        from token_recognition import SymbolAutomata
        automata = SymbolAutomata()
        
        self.assertTrue(automata.recognize(";"))
        self.assertTrue(automata.recognize(","))
        self.assertTrue(automata.recognize("("))
        self.assertTrue(automata.recognize(")"))
        self.assertTrue(automata.recognize("{"))
        self.assertTrue(automata.recognize("}"))
        
        self.assertFalse(automata.recognize("abc"))
        self.assertFalse(automata.recognize("123"))

def run_performance_test():
    """Run a simple performance test"""
    import time
    
    recognizer = TokenRecognizer()
    
    # Generate a large input
    large_input = "int " + " ".join([f"var{i} = {i};" for i in range(1000)])
    
    start_time = time.time()
    tokens = recognizer.tokenize(large_input)
    end_time = time.time()
    
    print(f"Performance Test Results:")
    print(f"Input length: {len(large_input)} characters")
    print(f"Tokens recognized: {len(tokens)}")
    print(f"Time taken: {end_time - start_time:.4f} seconds")
    print(f"Tokens per second: {len(tokens) / (end_time - start_time):.0f}")

if __name__ == "__main__":
    print("RUNNING TOKEN RECOGNITION TESTS")
    print("=" * 50)
    
    # Run unit tests
    unittest.main(verbosity=2, exit=False)
    
    # Run performance test
    print("\n" + "=" * 50)
    run_performance_test()






