# Enhanced Math Problem Classifier

This implementation provides an intelligent math problem classifier that can detect mathematical domains and estimate complexity using both LLM (Language Model) and fallback keyword-based methods.

## Features

### 🧠 **LLM-Powered Classification**
- Uses OpenAI GPT models for intelligent problem analysis
- Provides detailed domain classification with confidence scores
- Identifies subdomains and key mathematical concepts
- Estimates solving time based on problem complexity

### 🔄 **Fallback Classification**
- Keyword-based classification when LLM is unavailable
- Covers 10 mathematical domains with extensive keyword sets
- Maintains functionality even without API access

### 📊 **Enhanced Output**
- **Domain**: Primary mathematical field (algebra, geometry, combinatorics, etc.)
- **Complexity**: Difficulty level (easy, medium, hard, expert)
- **Confidence**: Classification confidence score (0.0 - 1.0)
- **Reasoning**: Explanation of classification decision
- **Subdomains**: Specific areas within the main domain
- **Key Concepts**: Mathematical concepts involved
- **Estimated Time**: Expected solving time in minutes

## Mathematical Domains Supported

1. **Algebra** - equations, polynomials, functions, variables, inequalities
2. **Geometry** - triangles, circles, angles, congruent, parallel, area, volume
3. **Combinatorics** - arrangements, combinations, permutations, counting
4. **Number Theory** - primes, divisibility, gcd, lcm, modulo, congruence
5. **Calculus** - derivatives, integrals, limits, continuity, differentiation
6. **Trigonometry** - sine, cosine, tangent, angles, trigonometric functions
7. **Probability** - probability, chance, odds, random, distribution
8. **Statistics** - mean, median, variance, standard deviation, data
9. **Linear Algebra** - matrices, vectors, eigenvalues, determinants
10. **Analysis** - sequences, series, convergence, continuity

## Installation & Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set OpenAI API Key (Optional)
To enable LLM features, set your OpenAI API key:

**Windows:**
```cmd
set OPENAI_API_KEY=your-api-key-here
```

**Linux/Mac:**
```bash
export OPENAI_API_KEY=your-api-key-here
```

**Python:**
```python
import os
os.environ["OPENAI_API_KEY"] = "your-api-key-here"
```

## Usage

### Interactive User Input

The classifier agent now supports interactive user input, allowing you to:

- **Input math problems directly**: Type or paste math problems for classification
- **Multi-line input support**: Enter complex problems across multiple lines
- **Interactive mode**: Classify multiple problems in one session
- **Sample problem option**: Use built-in sample problems for testing

**Quick Start with User Input:**
```bash
python classifier_input.py
```

**Features:**
- 📝 **Direct Input**: Type your math problem when prompted
- 🔄 **Interactive Loop**: Classify multiple problems without restarting
- 📊 **Rich Output**: Get detailed classification with confidence scores
- 🎯 **Multiple Methods**: LLM-based or keyword-based classification
- ⚡ **Real-time**: Instant classification results

### Basic Usage

```python
from agents.enhanced_classifier_agent import EnhancedClassifierAgent

# Create classifier
classifier = EnhancedClassifierAgent()

# Classify a problem
problem_text = "Find the area of a triangle with base 6 and height 8."
result = classifier.get_detailed_classification(problem_text)

print(f"Domain: {result['domain']}")
print(f"Complexity: {result['complexity']}")
print(f"Confidence: {result['confidence']:.2f}")
```

### Using the Orchestrator

```python
from orchestrator import SimpleOrchestrator

# Create orchestrator
orchestrator = SimpleOrchestrator()

# Check system health
health = orchestrator.health_check()
print(f"LLM Integration: {health['llm_integration']}")

# Get classification only
classification = orchestrator.get_classification_only(problem_text)

# Full problem solving workflow
result = orchestrator.solve_problem(problem_text)
```

### Adding Custom Domain Keywords

```python
# Add new keywords for existing domain
classifier.add_domain_keywords("geometry", ["polygon", "quadrilateral"])

# Add completely new domain
classifier.add_domain_keywords("topology", ["manifold", "homeomorphism", "continuity"])
```

## Examples

### Example 1: Simple Geometry Problem
```
Problem: "In triangle ABC, if angle A = 60° and angle B = 45°, find angle C."

Output:
Domain: geometry
Complexity: easy
Confidence: 0.85
Method: llm (or keyword_based if no API key)
Reasoning: Problem involves triangle properties and angle relationships
Estimated Time: 5 minutes
```

### Example 2: Complex Algebra Problem
```
Problem: "Prove that for all positive integers n, the polynomial x^n + y^n is irreducible over the rationals."

Output:
Domain: algebra
Complexity: expert
Confidence: 0.92
Method: llm
Reasoning: Advanced polynomial theory involving irreducibility and rational coefficients
Estimated Time: 45 minutes
```

## Testing

### Run the Demo
```bash
python demo_classifier.py
```

### Run Comprehensive Tests
```bash
python test_classifier.py
```

### Test LLM Integration
```bash
# Set API key first
export OPENAI_API_KEY=your-key
python test_classifier.py
```

## Configuration

The system can be configured through the `config.py` file:

```python
# OpenAI Configuration
OPENAI_MODEL = "gpt-4"  # or "gpt-3.5-turbo"
OPENAI_MAX_TOKENS = 1000
OPENAI_TEMPERATURE = 0.1

# Classification Thresholds
DOMAIN_CONFIDENCE_THRESHOLD = 0.7
COMPLEXITY_CONFIDENCE_THRESHOLD = 0.6
```

## Architecture

```
EnhancedClassifierAgent
├── LLM Classification (OpenAI GPT)
│   ├── Structured prompts for consistent output
│   ├── JSON response parsing
│   └── Error handling and fallback
└── Fallback Classification
    ├── Keyword-based domain detection
    ├── Complexity estimation algorithms
    └── Confidence scoring
```

## Benefits Over Hardcoded Classification

1. **Intelligence**: LLM understands context and mathematical concepts
2. **Flexibility**: Can handle novel problem types and wordings
3. **Accuracy**: Higher confidence scores and better reasoning
4. **Maintainability**: No need to manually update keyword lists
5. **Scalability**: Easy to add new domains and concepts
6. **Robustness**: Fallback ensures system always works

## Troubleshooting

### LLM Not Working
- Check if `OPENAI_API_KEY` is set correctly
- Verify API key has sufficient credits
- Check internet connection
- System will automatically fall back to keyword-based classification

### Low Confidence Scores
- Problem text might be unclear or ambiguous
- Consider adding more domain-specific keywords
- Check if problem fits existing domain categories

### Performance Issues
- Reduce `OPENAI_MAX_TOKENS` for faster responses
- Use `gpt-3.5-turbo` instead of `gpt-4` for cost optimization
- Implement caching for repeated problems

## Future Enhancements

- [ ] Multi-language support
- [ ] Problem difficulty calibration
- [ ] Learning from user feedback
- [ ] Integration with math databases
- [ ] Real-time complexity adjustment
- [ ] Collaborative classification with multiple agents

## Contributing

To add new mathematical domains or improve classification:

1. Add keywords to the `domains` dictionary in `EnhancedClassifierAgent`
2. Update the LLM prompt in `_create_classification_prompt`
3. Test with sample problems
4. Update documentation

## License

This implementation is part of the Math Olympiad Problem Solver project.
