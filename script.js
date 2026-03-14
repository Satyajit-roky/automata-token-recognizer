// JavaScript for Automata-Based Token Recognition System

class TokenRecognizer {
    constructor() {
        this.keywords = new Set([
            // C/C++ Keywords
            'int', 'float', 'double', 'char', 'bool', 'void', 'short', 'long', 'signed', 'unsigned',
            'if', 'else', 'while', 'for', 'do', 'switch', 'case', 'break', 'continue', 'return', 
            'default', 'const', 'static', 'extern', 'sizeof', 'typedef', 'struct', 'union', 'enum',
            'class', 'public', 'private', 'protected', 'virtual', 'inline', 'friend', 'operator',
            'new', 'delete', 'this', 'namespace', 'using', 'template', 'typename', 'try', 'catch',
            'throw', 'finally', 'goto', 'volatile', 'register', 'auto',
            
            // Java Keywords
            'abstract', 'assert', 'boolean', 'byte', 'extends', 'final', 'implements', 'import',
            'instanceof', 'interface', 'native', 'package', 'strictfp', 'super', 'synchronized',
            'transient', 'throws',
            
            // Python Keywords
            'and', 'as', 'async', 'await', 'def', 'del', 'elif', 'except', 'exec', 'global',
            'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'print', 'raise', 'with',
            'yield', 'True', 'False', 'None',
            
            // JavaScript Keywords
            'var', 'let', 'const', 'function', 'typeof', 'instanceof', 'debugger', 'export',
            'import', 'of',
            
            // Other Common Keywords
            'NULL', 'null', 'true', 'false', 'undefined', 'self', 'super', 'base', 'override',
            'sealed', 'partial', 'readonly', 'writeonly', 'internal', 'unsafe', 'fixed',
            'checked', 'unchecked', 'lock', 'stackalloc', 'sizeof', 'typeof', 
            'constexpr', 'noexcept', 'decltype', 'alignof'
        ]);
        
        this.operators = new Set([
            // Arithmetic Operators
            '+', '-', '*', '/', '%', '**', '//',
            
            // Assignment Operators
            '=', '+=', '-=', '*=', '/=', '%=', '**=', '//=', 
            '&=', '|=', '^=', '>>=', '<<=', ':=', '::=',
            
            // Comparison Operators
            '==', '!=', '===', '!==', '<', '>', '<=', '>=', '<=>', 'cmp',
            
            // Logical Operators
            '&&', '||', '!', 'and', 'or', 'not', 'xor',
            
            // Bitwise Operators
            '&', '|', '^', '~', '<<', '>>', '<<<', '>>>',
            
            // Increment/Decrement
            '++', '--',
            
            // Member Access
            '.', '->', '?.', '::', '->*', '.*',
            
            // Other Operators
            '?', ':', '??', '?:', '=>', '@', '$', '`',
            
            // Range Operators
            '..', '...', '::<', ':>',
            
            // Type Operators
            'is', 'isnot', 'as', 'typeof', 'sizeof', 'alignof', 'decltype',
            
            // Special Operators
            'new', 'delete', 'new[]', 'delete[]', 'co_await', 'co_yield',
            
            // Template/Special
            'template', 'typename', 'constexpr', 'noexcept'
        ]);
        
        this.symbols = new Set([
            // Delimiters
            ';', ',', '.', ':', '::',
            
            // Brackets and Parentheses
            '(', ')', '[', ']', '{', '}',
            
            // Special Characters
            '#', '@', '$', '`', '~',
            
            // Template/Generics
            '<', '>', '<%', '%>',
            
            // String/Character Markers
            '"', "'", '`',
            
            // Comments
            '//', '/*', '*/', '/**', '*/',
            
            // Preprocessor
            '#', '##',
            
            // Other Symbols
            '\\', '|', '&', '^', '%', '!', '?', '*'
        ]);
    }
    
    tokenize(input) {
        // Remove comments
        let cleaned = input.replace(/\/\/.*$/gm, '').replace(/\/\*[\s\S]*?\*\//g, '');
        
        // Enhanced tokenization pattern
        const pattern = /"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|\d+\.\d+[eE][+-]?\d+|\d+\.\d+|\d+[eE][+-]?\d+|\d+|\b(?:true|false|True|False)\b|\b(?:null|NULL|None|undefined)\b|&&|\|\||<<|>>|\+\+|--|===|!==|<=|>=|\+=|-=|\*=|\/=|%=|->|=>|\.\.\.|\*\*|\/\/|<<=|>>=|&=|\|=|\^=|::|->|\.\*|\?\?|\?:|===|!==|=>|\.\.\.|\.\.\.|[+\-*/%=!<>@#$`~]|[;,\(\)\{\}\[\]:\?\#@\\|&^%]|\w+|\.|\S/g;
        const tokens = cleaned.match(pattern) || [];
        
        return tokens.map((token, index) => this.classifyToken(token, index));
    }
    
    classifyToken(token, position) {
        // String literals and character constants
        if ((token.startsWith('"') && token.endsWith('"')) || (token.startsWith("'") && token.endsWith("'"))) {
            if (token.length === 3) { // Single character like 'a'
                return { type: 'character_constant', value: token, position };
            } else {
                return { type: 'string_literal', value: token, position };
            }
        }
        
        // Boolean literals
        if (token.toLowerCase() === 'true' || token.toLowerCase() === 'false') {
            return { type: 'boolean_literal', value: token, position };
        }
        
        // Null literals
        if (['null', 'NULL', 'None', 'undefined'].includes(token)) {
            return { type: 'null_literal', value: token, position };
        }
        
        // Keywords
        if (this.keywords.has(token)) {
            return { type: 'keyword', value: token, position };
        }
        
        // Numbers (including scientific notation)
        if (/^\d+\.\d+[eE][+-]?\d+$|^\d+\.\d+$|^\d+[eE][+-]?\d+$|^\d+$/.test(token)) {
            return { type: 'number', value: token, position };
        }
        
        // Identifiers
        if (/^[a-zA-Z_][a-zA-Z0-9_]*$/.test(token)) {
            return { type: 'identifier', value: token, position };
        }
        
        // Operators
        if (this.operators.has(token)) {
            return { type: 'operator', value: token, position };
        }
        
        // Symbols
        if (this.symbols.has(token)) {
            return { type: 'symbol', value: token, position };
        }
        
        return { type: 'unknown', value: token, position };
    }
}

// Global variables
let tokenRecognizer = new TokenRecognizer();
let tokenChart = null;

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    updateLineNumbers();
    initializeAutomataDiagrams();
    
    // Add line number update on input
    document.getElementById('codeInput').addEventListener('input', updateLineNumbers);
    document.getElementById('codeInput').addEventListener('scroll', syncLineNumbers);
});

function updateLineNumbers() {
    const textarea = document.getElementById('codeInput');
    const lineNumbers = document.getElementById('lineNumbers');
    const lines = textarea.value.split('\n').length;
    
    let numbers = '';
    for (let i = 1; i <= lines; i++) {
        numbers += i + '\n';
    }
    lineNumbers.textContent = numbers;
}

function syncLineNumbers() {
    const textarea = document.getElementById('codeInput');
    const lineNumbers = document.getElementById('lineNumbers');
    lineNumbers.scrollTop = textarea.scrollTop;
}

function analyzeCode() {
    const input = document.getElementById('codeInput').value;
    
    if (!input.trim()) {
        showNotification('Please enter some code to analyze', 'warning');
        return;
    }
    
    // Show loading state
    const analyzeBtn = document.querySelector('.analyze-btn');
    const originalContent = analyzeBtn.innerHTML;
    analyzeBtn.innerHTML = '<span class="loading"></span> Analyzing...';
    analyzeBtn.disabled = true;
    
    // Simulate processing delay for better UX
    setTimeout(() => {
        try {
            const tokens = tokenRecognizer.tokenize(input);
            displayResults(tokens);
            
            // Show results section
            document.getElementById('resultsSection').style.display = 'block';
            
            // Scroll to results
            document.getElementById('resultsSection').scrollIntoView({ 
                behavior: 'smooth', 
                block: 'start' 
            });
            
        } catch (error) {
            showNotification('Error analyzing code: ' + error.message, 'error');
        } finally {
            // Restore button
            analyzeBtn.innerHTML = originalContent;
            analyzeBtn.disabled = false;
        }
    }, 500);
}

function displayResults(tokens) {
    // Update total tokens
    document.getElementById('totalTokens').textContent = tokens.length;
    
    // Display tokens list
    displayTokensList(tokens);
    
    // Display summary statistics
    displaySummaryStats(tokens);
    
    // Update chart
    updateTokenChart(tokens);
}

function displayTokensList(tokens) {
    const tokensList = document.getElementById('tokensList');
    tokensList.innerHTML = '';
    
    tokens.forEach((token, index) => {
        const tokenItem = document.createElement('div');
        tokenItem.className = `token-item ${token.type}`;
        tokenItem.innerHTML = `
            <div class="token-info">
                <span class="token-type" style="color: ${getTokenColor(token.type)}">${token.type}</span>
                <span class="token-value">${token.value}</span>
            </div>
            <div class="token-position">#${index + 1}</div>
        `;
        tokensList.appendChild(tokenItem);
    });
}

function displaySummaryStats(tokens) {
    const summary = calculateSummary(tokens);
    const summaryStats = document.getElementById('summaryStats');
    
    summaryStats.innerHTML = '';
    
    Object.entries(summary).forEach(([type, count]) => {
        if (count > 0) {
            const statDiv = document.createElement('div');
            statDiv.className = 'summary-stat';
            statDiv.innerHTML = `
                <div class="summary-stat-value" style="color: ${getTokenColor(type)}">${count}</div>
                <div class="summary-stat-label">${type.charAt(0).toUpperCase() + type.slice(1)}</div>
            `;
            summaryStats.appendChild(statDiv);
        }
    });
}

function calculateSummary(tokens) {
    const summary = {
        keyword: 0,
        identifier: 0,
        number: 0,
        operator: 0,
        symbol: 0,
        unknown: 0
    };
    
    tokens.forEach(token => {
        summary[token.type]++;
    });
    
    return summary;
}

function updateTokenChart(tokens) {
    const summary = calculateSummary(tokens);
    const ctx = document.getElementById('tokenChart').getContext('2d');
    
    // Destroy existing chart if it exists
    if (tokenChart) {
        tokenChart.destroy();
    }
    
    // Filter out zero values
    const labels = Object.keys(summary).filter(key => summary[key] > 0);
    const data = labels.map(key => summary[key]);
    const colors = labels.map(key => getTokenColor(key));
    
    tokenChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: labels.map(label => label.charAt(0).toUpperCase() + label.slice(1)),
            datasets: [{
                data: data,
                backgroundColor: colors,
                borderColor: '#1e293b',
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        color: '#f1f5f9',
                        padding: 15,
                        font: {
                            size: 12
                        }
                    }
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            const label = context.label || '';
                            const value = context.parsed || 0;
                            const total = context.dataset.data.reduce((a, b) => a + b, 0);
                            const percentage = ((value / total) * 100).toFixed(1);
                            return `${label}: ${value} (${percentage}%)`;
                        }
                    }
                }
            }
        }
    });
}

function getTokenColor(type) {
    const colors = {
        keyword: '#ff79c6',
        identifier: '#50fa7b',
        number: '#bd93f9',
        operator: '#ff79c6',
        symbol: '#f1fa8c',
        string_literal: '#f8f8f2',
        character_constant: '#ffb86c',
        boolean_literal: '#8be9fd',
        null_literal: '#6272a4',
        unknown: '#94a3b8'
    };
    return colors[type] || '#94a3b8';
}

function updateLanguageHint() {
    const languageSelect = document.getElementById('languageSelect');
    const codeInput = document.getElementById('codeInput');
    const selectedLanguage = languageSelect.value;
    
    const languageExamples = {
        general: `// General/Multiple Languages Example
int a = 10;
float result = 3.14 + 2.5;
if (x > 0) { return x; }`,
        cpp: `// C++ Example
#include <iostream>
using namespace std;

int main() {
    int a = 10;
    float result = 3.14 + 2.5;
    if (a > 0) {
        cout << "Hello, World!" << endl;
        return a;
    }
    return 0;
}`,
        java: `// Java Example
public class Calculator {
    public static void main(String[] args) {
        int a = 10;
        double result = 3.14 + 2.5;
        if (a > 0) {
            System.out.println("Hello, World!");
            return a;
        }
    }
}`,
        python: `# Python Example
def calculate(a, b):
    result = 3.14 + 2.5
    if a > 0:
        print("Hello, World!")
        return a
    return None

if __name__ == "__main__":
    calculate(10, 20)`,
        javascript: `// JavaScript Example
const calculate = (a, b) => {
    let result = 3.14 + 2.5;
    if (a > 0) {
        console.log("Hello, World!");
        return a;
    }
    return null;
};

calculate(10, 20);`,
        csharp: `// C# Example
using System;

class Calculator {
    static void Main(string[] args) {
        int a = 10;
        double result = 3.14 + 2.5;
        if (a > 0) {
            Console.WriteLine("Hello, World!");
            return;
        }
    }
}`,
        go: `// Go Example
package main

import "fmt"

func calculate(a int, b int) int {
    result := 3.14 + 2.5
    if a > 0 {
        fmt.Println("Hello, World!")
        return a
    }
    return 0
}

func main() {
    calculate(10, 20)
}`,
        rust: `// Rust Example
fn calculate(a: i32, b: i32) -> i32 {
    let result = 3.14 + 2.5;
    if a > 0 {
        println!("Hello, World!");
        return a;
    }
    0
}

fn main() {
    calculate(10, 20);
}`,
        swift: `// Swift Example
func calculate(_ a: Int, _ b: Int) -> Int {
    let result = 3.14 + 2.5
    if a > 0 {
        print("Hello, World!")
        return a
    }
    return 0
}

calculate(10, 20)`
    };
    
    if (languageExamples[selectedLanguage]) {
        codeInput.value = languageExamples[selectedLanguage];
        updateLineNumbers();
        showNotification(`Loaded ${selectedLanguage.toUpperCase()} example`, 'info');
    }
}

function showHelp() {
    const helpContent = `
        <h3>🚀 Token Recognition Help</h3>
        
        <h4>📝 Supported Languages</h4>
        <ul>
            <li><strong>C/C++</strong> - Complete C++ syntax including templates</li>
            <li><strong>Java</strong> - Full Java language support</li>
            <li><strong>Python</strong> - Python 3.x syntax</li>
            <li><strong>JavaScript</strong> - ES6+ features</li>
            <li><strong>C#</strong> - Complete C# support</li>
            <li><strong>Go</strong> - Go language syntax</li>
            <li><strong>Rust</strong> - Rust language features</li>
            <li><strong>Swift</strong> - Swift syntax</li>
            <li><strong>And many more!</strong></li>
        </ul>
        
        <h4>🔍 What We Recognize</h4>
        <ul>
            <li><strong>Keywords:</strong> if, while, for, class, def, etc.</li>
            <li><strong>Identifiers:</strong> variable names, function names</li>
            <li><strong>Numbers:</strong> integers, floats, scientific notation</li>
            <li><strong>Strings:</strong> "Hello", 'World', escape sequences</li>
            <li><strong>Operators:</strong> +, -, *, /, ==, !=, &&, ||, etc.</li>
            <li><strong>Symbols:</strong> ;, ,, (), [], {}, :, ?, @, etc.</li>
            <li><strong>Literals:</strong> true, false, null, undefined, etc.</li>
        </ul>
        
        <h4>💡 Tips</h4>
        <ul>
            <li>Paste any programming code and click "Analyze Tokens"</li>
            <li>Comments are automatically removed</li>
            <li>Try complex examples with multiple features</li>
            <li>Check the token summary and chart for insights</li>
        </ul>
        
        <h4>🎯 Example Inputs</h4>
        <ul>
            <li><code>int x = 42; if (x > 0) return x;</code></li>
            <li><code>def func(): return True</code></li>
            <li><code>const arr = [1, 2, 3]; arr.map(x => x * 2)</code></li>
            <li><code>template<typename T> class Container { T value; };</code></li>
        </ul>
    `;
    
    // Create modal
    const modal = document.createElement('div');
    modal.className = 'help-modal';
    modal.innerHTML = `
        <div class="help-content">
            <div class="help-header">
                <h2>📚 Token Recognition Guide</h2>
                <button class="close-btn" onclick="closeHelp()">&times;</button>
            </div>
            <div class="help-body">
                ${helpContent}
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
    modal.style.display = 'flex';
}

function closeHelp() {
    const modal = document.querySelector('.help-modal');
    if (modal) {
        modal.remove();
    }
}

function loadExample() {
    const examples = [
        `// C++ Example with Templates
#include <iostream>
template<typename T> class Container {
private:
    T value;
public:
    Container(T v) : value(v) {}
    T getValue() const { return value; }
};

int main() {
    Container<int> c(42);
    std::cout << c.getValue() << std::endl;
    return 0;
}`,
        `// JavaScript ES6+ Example
const calculate = async (x, y) => {
    const result = x + y * 2;
    if (result > 100) {
        return await Promise.resolve(result);
    }
    return null;
};

const arr = [1, 2, 3, 4, 5];
const filtered = arr.filter(x => x % 2 === 0);
console.log(filtered);`,
        `// Python Example with Classes
class Calculator:
    def __init__(self, name):
        self.name = name
    
    def calculate(self, x, y):
        result = x ** 2 + y ** 2
        return result if result > 0 else None

calc = Calculator("Scientific")
print(calc.calculate(3, 4))`,
        `// Java Example with Generics
import java.util.*;

public class Main<T> {
    private List<T> items = new ArrayList<>();
    
    public void add(T item) {
        items.add(item);
    }
    
    public Optional<T> getFirst() {
        return items.isEmpty() ? Optional.empty() : Optional.of(items.get(0));
    }
}`,
        `// Rust Example with Pattern Matching
enum Result<T, E> {
    Ok(T),
    Err(E),
}

fn process_result<T, E>(result: Result<T, E>) -> String {
    match result {
        Result::Ok(value) => format!("Success: {:?}", value),
        Result::Err(error) => format!("Error: {:?}", error),
    }
}`,
        `// Go Example with Goroutines
package main

import (
    "fmt"
    "sync"
)

func worker(id int, jobs <-chan int, wg *sync.WaitGroup) {
    defer wg.Done()
    for j := range jobs {
        fmt.Printf("Worker %d processing job %d\\n", id, j)
    }
}`,
        `// Swift Example with Optionals
func calculate(_ numbers: [Int]?) -> Int? {
    guard let numbers = numbers else { return nil }
    return numbers.reduce(0, +)
}

let result = calculate([1, 2, 3, 4, 5])
if let value = result {
    print("Result: \\(value)")
}`,
        `// Complex Mixed Language Example
int main() {
    auto lambda = [](int x, int y) { return x <=> y; };
    constexpr bool flag = true;
    std::vector<int> data = {1, 2, 3};
    
    if (flag && !data.empty()) {
        for (auto& item : data) {
            item *= 2;
        }
    }
    return 0;
}`
    ];
    
    const randomExample = examples[Math.floor(Math.random() * examples.length)];
    document.getElementById('codeInput').value = randomExample;
    updateLineNumbers();
    
    showNotification('Complex example loaded successfully', 'success');
}

function clearInput() {
    document.getElementById('codeInput').value = '';
    updateLineNumbers();
    document.getElementById('resultsSection').style.display = 'none';
    
    showNotification('Input cleared', 'info');
}

function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.innerHTML = `
        <i class="fas fa-${getNotificationIcon(type)}"></i>
        <span>${message}</span>
    `;
    
    // Add styles
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 1rem 1.5rem;
        border-radius: 8px;
        background: ${getNotificationColor(type)};
        color: white;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
        z-index: 1000;
        display: flex;
        align-items: center;
        gap: 0.5rem;
        animation: slideIn 0.3s ease;
        max-width: 400px;
    `;
    
    document.body.appendChild(notification);
    
    // Remove after 3 seconds
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => {
            document.body.removeChild(notification);
        }, 300);
    }, 3000);
}

function getNotificationIcon(type) {
    const icons = {
        success: 'check-circle',
        error: 'exclamation-circle',
        warning: 'exclamation-triangle',
        info: 'info-circle'
    };
    return icons[type] || 'info-circle';
}

function getNotificationColor(type) {
    const colors = {
        success: '#10b981',
        error: '#ef4444',
        warning: '#f59e0b',
        info: '#6366f1'
    };
    return colors[type] || '#6366f1';
}

function initializeAutomataDiagrams() {
    // Keyword Automata Diagram
    document.getElementById('keywordDiagram').innerHTML = `
        <div style="text-align: center;">
            <span style="color: #50fa7b;">START</span> → [Lookup in Set] → <span style="color: #ff79c6;">ACCEPTED/REJECTED</span>
        </div>
    `;
    
    // Identifier Automata Diagram
    document.getElementById('identifierDiagram').innerHTML = `
        <div style="text-align: center;">
            <span style="color: #50fa7b;">START</span> → [letter/_] → <span style="color: #bd93f9;">ID</span> → [letter/digit/_] → <span style="color: #50fa7b;">ACCEPTED</span>
        </div>
    `;
    
    // Number Automata Diagram
    document.getElementById('numberDiagram').innerHTML = `
        <div style="text-align: center;">
            <span style="color: #50fa7b;">START</span> → [digit] → <span style="color: #bd93f9;">NUM</span> → [.] → <span style="color: #bd93f9;">DEC</span> → [digit] → <span style="color: #50fa7b;">ACCEPTED</span>
        </div>
    `;
    
    // Operator Automata Diagram
    document.getElementById('operatorDiagram').innerHTML = `
        <div style="text-align: center;">
            <span style="color: #50fa7b;">START</span> → [Lookup in Set] → <span style="color: #ff79c6;">ACCEPTED/REJECTED</span>
        </div>
    `;
}

// Add CSS animations
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);
