# Contributing to RALOP

Thank you for your interest in contributing to RALOP! This is an early-stage research project exploring how LLMs can help de-polarize society.

## How to Contribute

### Reporting Issues

If you find a bug or have a suggestion:
1. Check existing issues first
2. Create a new issue with:
   - Clear title
   - Detailed description
   - Steps to reproduce (for bugs)
   - Expected vs. actual behavior

### Code Contributions

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Make your changes
4. Add tests if appropriate
5. Commit with a clear message
6. Push to your fork
7. Create a pull request

### Development Setup

```bash
# Clone the repository
git clone https://github.com/awesomejerry/ralop.git
cd ralop

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment variables
cp .env.example .env
# Edit .env with your API keys

# Run tests
pytest tests/

# Format code
black .
flake8 .
```

## Project Structure

- `agents/` - LLM agent implementations
- `core/` - Core business logic (LLM wrapper, etc.)
- `app/` - Web application code
- `data/` - Prompts, examples, and data
- `tests/` - Test files
- `docs/` - Documentation and research

## Code Style

- Use **Black** for code formatting
- Follow **PEP 8** guidelines
- Write docstrings for all functions and classes
- Add type hints where appropriate

## Commit Messages

Use clear, descriptive commit messages:
```
Add perspective-taking agent functionality

- Implement explain_viewpoint method
- Add suggest_followup helper
- Add tests for main methods
```

## Testing

- Write tests for new features
- Ensure all tests pass before submitting PRs
- Aim for good test coverage

## Research Contributions

We welcome research contributions:
- Academic papers relevant to de-polarization
- Case studies of similar systems
- Analysis of what works/doesn't work
- Ethical considerations and safety frameworks

Add research to `docs/RESEARCH.md` or create new docs files.

## Code of Conduct

Be respectful, constructive, and inclusive. We're all here to learn and build something meaningful.

## Getting Help

- Open an issue for questions
- Join discussions in existing issues/PRs
- Check `docs/` for documentation

---

Again, thank you for contributing! Every bit helps move this project forward.
