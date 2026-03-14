"""
Automata-Based Token Recognition System
========================================

This system uses finite automata to recognize different types of tokens
in source code during lexical analysis phase of compilation.

Token Types:
- Keywords (int, float, if, else, while, return, etc.)
- Identifiers (variable names, function names)
- Numbers (integers and floating point)
- Operators (+, -, *, /, =, etc.)
- Special Symbols (;, ,, (, ), {, }, etc.)
"""

import re
from typing import List, Tuple, Dict, Optional
from enum import Enum

class TokenType(Enum):
    KEYWORD = "Keyword"
    IDENTIFIER = "Identifier"
    NUMBER = "Number"
    OPERATOR = "Operator"
    SYMBOL = "Symbol"
    STRING_LITERAL = "String Literal"
    CHARACTER_CONSTANT = "Character Constant"
    BOOLEAN_LITERAL = "Boolean Literal"
    NULL_LITERAL = "Null Literal"
    UNKNOWN = "Unknown"

class Token:
    def __init__(self, token_type: TokenType, value: str, position: int):
        self.type = token_type
        self.value = value
        self.position = position
    
    def __str__(self):
        return f"{self.type.value} : {self.value}"

class FiniteAutomata:
    """Base class for finite automata implementations"""
    
    def __init__(self, name: str):
        self.name = name
        self.current_state = "start"
        self.accepted_states = set()
        self.transitions = {}
    
    def reset(self):
        """Reset automaton to initial state"""
        self.current_state = "start"
    
    def transition(self, input_char: str) -> bool:
        """Make a transition based on input character"""
        if self.current_state in self.transitions and input_char in self.transitions[self.current_state]:
            self.current_state = self.transitions[self.current_state][input_char]
            return True
        return False
    
    def is_accepted(self) -> bool:
        """Check if current state is an accepted state"""
        return self.current_state in self.accepted_states

class KeywordAutomata(FiniteAutomata):
    """Finite automaton for keyword recognition"""
    
    def __init__(self):
        super().__init__("Keyword Automata")
        self.keywords = {
            # C/C++ Keywords
            'int', 'float', 'double', 'char', 'bool', 'void', 'short', 'long', 'signed', 'unsigned',
            'if', 'else', 'while', 'for', 'do', 'switch', 'case', 'break', 'continue', 'return', 
            'default', 'const', 'static', 'extern', 'sizeof', 'typedef', 'struct', 'union', 'enum',
            'class', 'public', 'private', 'protected', 'virtual', 'inline', 'friend', 'operator',
            'new', 'delete', 'this', 'namespace', 'using', 'template', 'typename', 'try', 'catch',
            'throw', 'finally', 'goto', 'volatile', 'register', 'auto',
            
            # Java Keywords
            'abstract', 'assert', 'boolean', 'byte', 'extends', 'final', 'implements', 'import',
            'instanceof', 'interface', 'native', 'package', 'strictfp', 'super', 'synchronized',
            'transient', 'throws',
            
            # Python Keywords
            'and', 'as', 'async', 'await', 'def', 'del', 'elif', 'except', 'exec', 'global',
            'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'print', 'raise', 'with',
            'yield', 'True', 'False', 'None',
            
            # JavaScript Keywords
            'var', 'let', 'const', 'function', 'typeof', 'instanceof', 'debugger', 'export',
            'import', 'of',
            
            # Other Common Keywords
            'NULL', 'null', 'true', 'false', 'undefined', 'self', 'super', 'base', 'override',
            'sealed', 'partial', 'readonly', 'writeonly', 'internal', 'unsafe', 'fixed',
            'checked', 'unchecked', 'lock', 'stackalloc', 'sizeof', 'typeof'
        }
    
    def recognize(self, word: str) -> bool:
        """Check if the word is a keyword"""
        return word in self.keywords

class IdentifierAutomata(FiniteAutomata):
    """Finite automaton for identifier recognition"""
    
    def __init__(self):
        super().__init__("Identifier Automata")
        self.transitions = {
            'start': {
                'letter': 'identifier',
                'underscore': 'identifier'
            },
            'identifier': {
                'letter': 'identifier',
                'digit': 'identifier',
                'underscore': 'identifier'
            }
        }
        self.accepted_states = {'identifier'}
    
    def recognize(self, word: str) -> bool:
        """Check if the word follows identifier pattern"""
        if not word:
            return False
        
        self.reset()
        
        for char in word:
            char_type = self._get_char_type(char)
            if not self.transition(char_type):
                return False
        
        return self.is_accepted()
    
    def _get_char_type(self, char: str) -> str:
        """Categorize character type for transitions"""
        if char.isalpha():
            return 'letter'
        elif char.isdigit():
            return 'digit'
        elif char == '_':
            return 'underscore'
        return 'other'

class NumberAutomata(FiniteAutomata):
    """Finite automaton for number recognition (integers and floats)"""
    
    def __init__(self):
        super().__init__("Number Automata")
        self.transitions = {
            'start': {
                'digit': 'integer',
                'dot': 'decimal_start'
            },
            'integer': {
                'digit': 'integer',
                'dot': 'decimal'
            },
            'decimal_start': {
                'digit': 'decimal'
            },
            'decimal': {
                'digit': 'decimal'
            }
        }
        self.accepted_states = {'integer', 'decimal'}
    
    def recognize(self, word: str) -> bool:
        """Check if the word follows number pattern"""
        if not word:
            return False
        
        self.reset()
        
        for char in word:
            char_type = self._get_char_type(char)
            if not self.transition(char_type):
                return False
        
        return self.is_accepted()
    
    def _get_char_type(self, char: str) -> str:
        """Categorize character type for transitions"""
        if char.isdigit():
            return 'digit'
        elif char == '.':
            return 'dot'
        return 'other'

class OperatorAutomata(FiniteAutomata):
    """Finite automaton for operator recognition"""
    
    def __init__(self):
        super().__init__("Operator Automata")
        self.operators = {
            # Arithmetic Operators
            '+', '-', '*', '/', '%', '**', '//',
            
            # Assignment Operators
            '=', '+=', '-=', '*=', '/=', '%=', '**=', '//=', 
            '&=', '|=', '^=', '>>=', '<<=', ':=', '::=',
            
            # Comparison Operators
            '==', '!=', '===', '!==', '<', '>', '<=', '>=', '<=>', 'cmp',
            
            # Logical Operators
            '&&', '||', '!', 'and', 'or', 'not', 'xor',
            
            # Bitwise Operators
            '&', '|', '^', '~', '<<', '>>', '<<<', '>>>',
            
            # Increment/Decrement
            '++', '--',
            
            # Member Access
            '.', '->', '?.', '::', '->*', '.*',
            
            # Other Operators
            '??', '`',
            
            # Range Operators
            '..', '...', '::<', ':>',
            
            # Type Operators
            'is', 'isnot', 'as', 'typeof', 'sizeof', 'alignof', 'decltype',
            
            # Special Operators
            'new', 'delete', 'new[]', 'delete[]', 'co_await', 'co_yield',
            
            # Template/Special
            'template', 'typename', 'constexpr', 'noexcept'
        }
    
    def recognize(self, word: str) -> bool:
        """Check if the word is an operator"""
        return word in self.operators

class SymbolAutomata(FiniteAutomata):
    """Finite automaton for special symbol recognition"""
    
    def __init__(self):
        super().__init__("Symbol Automata")
        self.symbols = {
            # Delimiters
            ';', ',', ':',
            
            # Brackets and Parentheses
            '(', ')', '[', ']', '{', '}',
            
            # Special Characters
            '#', '@', '$', '~',
            
            # Template/Generics
            '<', '>',
            
            # String/Character Markers
            '"', "'", '`',
            
            # Comments
            '//', '/*', '*/', '/**', '*/',
            
            # Preprocessor
            '#', '##',
            
            # Other Symbols
            '\\', '|', '&', '^', '%', '!', '?', '*'
        }
    
    def recognize(self, word: str) -> bool:
        """Check if the word is a special symbol"""
        return word in self.symbols

class TokenRecognizer:
    """Main token recognition system using finite automata"""
    
    def __init__(self):
        self.keyword_automata = KeywordAutomata()
        self.identifier_automata = IdentifierAutomata()
        self.number_automata = NumberAutomata()
        self.operator_automata = OperatorAutomata()
        self.symbol_automata = SymbolAutomata()
        
        self.tokens: List[Token] = []
        self.position = 0
    
    def tokenize(self, input_text: str) -> List[Token]:
        """Tokenize the input text and return list of tokens"""
        self.tokens = []
        self.position = 0
        
        # Remove comments and extra whitespace
        cleaned_text = self._preprocess_input(input_text)
        
        # Split into tokens
        raw_tokens = self._split_into_tokens(cleaned_text)
        
        # Classify each token
        for raw_token in raw_tokens:
            if raw_token.strip():  # Skip empty tokens
                token = self._classify_token(raw_token)
                if token:
                    self.tokens.append(token)
        
        return self.tokens
    
    def _preprocess_input(self, text: str) -> str:
        """Remove comments and normalize whitespace"""
        # Remove single-line comments
        text = re.sub(r'//.*', '', text)
        # Remove multi-line comments
        text = re.sub(r'/\*.*?\*/', '', text, flags=re.DOTALL)
        # Normalize whitespace but keep necessary spaces
        return text
    
    def _split_into_tokens(self, text: str) -> List[str]:
        """Split input text into potential tokens"""
        # Pattern to match different token types - order matters!
        pattern = r'''
            "(?:[^"\\]|\\.)*"                  |  # Double quoted strings
            '(?:[^'\\]|\\.)*'                  |  # Single quoted strings
            \d+\.\d+[eE][+-]?\d+               |  # Scientific notation floats
            \d+\.\d+                            |  # Floating point numbers (must come before integers)
            \d+[eE][+-]?\d+                    |  # Scientific notation integers
            \d+                                  |  # Integers
            \b(?:true|false|True|False)\b         |  # Boolean literals
            \b(?:null|NULL|None|undefined)\b     |  # Null literals
            \+=|-=|\*=|/=|%=|<<=|>>=|&=|\|=|\^=|===|!==|==|!=|<=|>=|&&|\|\||<<|>>|\+\+|--|->|=>|\.\.\.|\*\*|\/\/|::|->|\.\*|\?\?|\?:|=>|===|!==|=>|\.\.\.|\.\.\.  |  # Compound operators (must come first)
            [+\-*/%!<>@#$`~]                     |  # Single-character operators
            [;,\(\)\{\}\[\]:\?\#@\\]             |  # Special symbols (must come after operators)
            \w+                                   |  # Words (keywords, identifiers)
            \.                                     |  # Dot operator
            \S                                     # Any other non-whitespace character
        '''
        
        tokens = re.findall(pattern, text, re.VERBOSE)
        return [token for token in tokens if token and token.strip()]
    
    def _classify_token(self, token: str) -> Optional[Token]:
        """Classify a token using finite automata"""
        # Try string literals first
        if (token.startswith('"') and token.endswith('"')) or (token.startswith("'") and token.endswith("'")):
            if len(token) == 3:  # Single character like 'a'
                return Token(TokenType.CHARACTER_CONSTANT, token, self.position)
            else:
                return Token(TokenType.STRING_LITERAL, token, self.position)
        
        # Try boolean literals
        if token.lower() in ['true', 'false']:
            return Token(TokenType.BOOLEAN_LITERAL, token, self.position)
        
        # Try null literals
        if token in ['null', 'NULL', 'None', 'undefined']:
            return Token(TokenType.NULL_LITERAL, token, self.position)
        
        # Try keyword
        if self.keyword_automata.recognize(token):
            return Token(TokenType.KEYWORD, token, self.position)
        
        # Try number
        if self.number_automata.recognize(token):
            return Token(TokenType.NUMBER, token, self.position)
        
        # Try identifier
        if self.identifier_automata.recognize(token):
            return Token(TokenType.IDENTIFIER, token, self.position)
        
        # Try operator
        if self.operator_automata.recognize(token):
            return Token(TokenType.OPERATOR, token, self.position)
        
        # Try symbol
        if self.symbol_automata.recognize(token):
            return Token(TokenType.SYMBOL, token, self.position)
        
        # Unknown token
        return Token(TokenType.UNKNOWN, token, self.position)
    
    def print_tokens(self):
        """Print all recognized tokens"""
        print("\n" + "="*50)
        print("TOKEN RECOGNITION RESULTS")
        print("="*50)
        
        for token in self.tokens:
            print(token)
        
        print(f"\nTotal tokens recognized: {len(self.tokens)}")
        print("="*50)
    
    def get_token_summary(self) -> Dict[str, int]:
        """Get summary of token types"""
        summary = {}
        for token_type in TokenType:
            summary[token_type.value] = 0
        
        for token in self.tokens:
            summary[token.type.value] += 1
        
        return summary

def main():
    """Main function to demonstrate the token recognition system"""
    print("AUTOMATA-BASED TOKEN RECOGNITION SYSTEM")
    print("="*50)
    
    recognizer = TokenRecognizer()
    
    # Comprehensive test cases covering all token types
    test_cases = [
        # Basic tokens
        "int a = 10;",
        "float result = 3.14 + 2.5;",
        "if (x > 0) { return x; }",
        "while (count <= 100) { sum += count; count++; }",
        "int calculate(int a, int b) { return a * b + (a / b); }",
        
        # String literals and character constants
        'char c = \'a\'; string name = "John Doe";',
        'printf("Hello, World!\\n");',
        'path = "C:\\\\Program Files\\\\app.exe";',
        
        # Boolean and null literals
        'bool isActive = true; var data = null; var result = undefined;',
        'if (flag == false && ptr != NULL) { return; }',
        
        # Advanced operators
        'x += y; z *= 2; a <<= 4; b >>= 2; c ^= d;',
        'obj->method(); ptr->member; obj.property; obj?.method();',
        'a === b; c !== d; e <=> f; g ?? h;',
        
        # Scientific notation and advanced numbers
        'double pi = 3.14159e-10; float large = 1.23e+15;',
        'int hex = 0xFF; long big = 1234567890L;',
        
        # Template and advanced features
        'template<typename T> class Container { T value; };',
        'auto result = std::vector<int>{1, 2, 3};',
        'constexpr int size = 42; noexcept(false) { throw; }',
        
        # Python-style operators
        'x and y or not z; a is not b; c in d;',
        'lambda x: x * 2; async def func(): await coro();',
        
        # JavaScript features
        'const arrow = (x, y) => x + y; let obj = {a: 1, b: 2};',
        'typeof x === "undefined" ? null : x;',
        
        # Complex expressions with all token types
        '''
        // Multi-line comment example
        #include <iostream>
        using namespace std;
        
        template<typename T>
        class Calculator {
        private:
            T result;
        public:
            Calculator() : result(0) {}
            
            T calculate(T a, T b) {
                if (a > b && b != 0) {
                    result = (a * b) + (a / b) - (a % b);
                } else if (a <= b || b == 0) {
                    result = a + b;
                }
                return result;
            }
            
            bool isValid() const noexcept {
                return result != nullptr && result >= 0;
            }
        };
        '''
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\nTest Case {i}:")
        print("-" * 30)
        # Show first 100 chars of test case
        display_text = test_case.replace('\n', '\\n')[:100] + ("..." if len(test_case) > 100 else "")
        print(f"Input: {display_text}")
        
        tokens = recognizer.tokenize(test_case)
        recognizer.print_tokens()
        
        # Print summary
        summary = recognizer.get_token_summary()
        print("\nToken Summary:")
        for token_type, count in summary.items():
            if count > 0:
                print(f"  {token_type}: {count}")

def interactive_mode():
    """Interactive mode for user input"""
    recognizer = TokenRecognizer()
    
    print("\nINTERACTIVE MODE")
    print("Enter your code (type 'exit' to quit):")
    
    while True:
        user_input = input("\n> ")
        if user_input.lower() == 'exit':
            break
        
        if user_input.strip():
            tokens = recognizer.tokenize(user_input)
            recognizer.print_tokens()

if __name__ == "__main__":
    # Run demonstration
    main()
    
    # Uncomment to enable interactive mode
    # interactive_mode()
