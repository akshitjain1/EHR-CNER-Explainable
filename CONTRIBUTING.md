# Contributing to EHR Clinical Entity Recognition

Thank you for your interest in contributing to this project! 

## How to Contribute

### Reporting Issues
- Use the GitHub issue tracker
- Provide clear description and steps to reproduce
- Include error messages and screenshots if applicable

### Submitting Changes
1. Fork the repository
2. Create a feature branch
3. Make your changes with clear commit messages
4. Ensure all tests pass
5. Update documentation as needed
6. Submit a pull request

### Code Style
- Follow PEP 8 for Python code
- Add docstrings to functions
- Include type hints where appropriate
- Keep functions focused and modular

### Testing
- Add tests for new features
- Ensure existing tests pass
- Test with different clinical text samples

### Documentation
- Update README.md if adding features
- Add docstrings to new functions
- Update MODEL_PERFORMANCE_NOTES.md if changing evaluation

## Development Setup

```bash
# Clone repository
git clone https://github.com/yourusername/EHR-CNER-Explainable.git
cd EHR-CNER-Explainable

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run tests
python test_ner.py
python test_evaluation.py
```

## Areas for Contribution

### High Priority
- [ ] Add more test cases
- [ ] Improve medication entity recognition
- [ ] Support for batch processing
- [ ] API endpoint creation

### Medium Priority
- [ ] Multi-language support
- [ ] Model fine-tuning scripts
- [ ] Docker containerization
- [ ] Attention visualization

### Documentation
- [ ] Video tutorials
- [ ] More usage examples
- [ ] Performance benchmarks
- [ ] Deployment guide

Thank you for contributing! 🙏
