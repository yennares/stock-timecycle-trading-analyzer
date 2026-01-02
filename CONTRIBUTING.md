# Contributing to Time Cycle Strategy Analyzer

First off, thank you for considering contributing to Time Cycle Strategy Analyzer! It's people like you that make this tool better for everyone.

## 🤝 How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the existing issues to avoid duplicates. When you create a bug report, include as many details as possible:

- **Use a clear and descriptive title**
- **Describe the exact steps to reproduce the problem**
- **Provide specific examples** (stock symbols, dates, etc.)
- **Describe the behavior you observed** and what you expected
- **Include screenshots** if applicable
- **Specify your environment**: OS, Python version, Streamlit version

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion:

- **Use a clear and descriptive title**
- **Provide a detailed description** of the suggested enhancement
- **Explain why this enhancement would be useful**
- **List some examples** of how it would be used

### Pull Requests

1. **Fork the repository** and create your branch from `main`
2. **Make your changes** following the code style guidelines below
3. **Test your changes** thoroughly
4. **Update documentation** if needed
5. **Write a clear commit message**
6. **Submit a pull request**

## 💻 Development Setup

1. Clone your fork:
```bash
git clone https://github.com/your-username/stock-timecycle-trading-analyzer.git
cd stock-timecycle-trading-analyzer
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
streamlit run Single_Stock_Analysis.py
```

## 📝 Code Style Guidelines

### Python Code

- Follow [PEP 8](https://pep8.org/) style guide
- Use meaningful variable and function names
- Add docstrings to functions (Google style preferred)
- Keep functions focused on a single responsibility
- Add comments for complex logic

Example:
```python
def calculate_direction(percentage_diff, threshold=0.05):
    """
    Calculate direction based on percentage difference

    Args:
        percentage_diff (float): Percentage difference
        threshold (float): Threshold for bullish (default 0.05%)

    Returns:
        str: 'Bullish', 'Bearish', or 'Flat'
    """
    if percentage_diff >= threshold:
        return 'Bullish'
    elif percentage_diff < 0:
        return 'Bearish'
    else:
        return 'Flat'
```

### Streamlit Code

- Use clear section headers with markdown
- Add helpful tooltips to user inputs
- Provide progress indicators for long operations
- Display user-friendly error messages
- Keep UI consistent across pages

### File Organization

- **Utility functions**: Add to `utils.py`
- **Stock configurations**: Add to `stock_config.py`
- **New analysis pages**: Create in `pages/` directory
- **Keep imports organized**: Standard library → Third-party → Local

## 🧪 Testing

Before submitting a pull request:

1. **Test with different stock symbols** (Indian, US, other markets)
2. **Test with edge cases** (invalid symbols, date ranges, etc.)
3. **Test all three analysis modes**
4. **Verify CSV exports work correctly**
5. **Check for performance issues** with large stock lists

## 📚 Documentation

When adding new features:

- Update the README.md with usage instructions
- Add docstrings to new functions
- Update CONTRIBUTING.md if adding new development guidelines
- Consider adding examples in code comments

## 🎯 Priority Areas for Contribution

We especially welcome contributions in these areas:

### High Priority
- [ ] Add visualization charts (candlestick, line charts)
- [ ] Implement unit tests
- [ ] Add backtesting functionality
- [ ] Performance optimization for large datasets

### Medium Priority
- [ ] Add more technical indicators
- [ ] Create sector-based stock lists
- [ ] Add data caching for faster repeated queries
- [ ] Improve mobile responsiveness

### Low Priority
- [ ] Add dark mode
- [ ] Implement user preferences saving
- [ ] Add internationalization (i18n)
- [ ] Create CLI interface

## 📋 Commit Message Guidelines

Use clear, descriptive commit messages:

- **feat**: New feature
- **fix**: Bug fix
- **docs**: Documentation changes
- **style**: Code style changes (formatting, etc.)
- **refactor**: Code refactoring
- **test**: Adding or updating tests
- **chore**: Maintenance tasks

Examples:
```
feat: Add support for cryptocurrency symbols
fix: Handle delisted stocks in multi-stock analysis
docs: Update README with installation instructions
refactor: Extract common date parsing logic to utils
```

## ❓ Questions?

Feel free to ask questions by:
- Opening a [GitHub Issue](../../issues)
- Starting a [Discussion](../../discussions)

## 📜 Code of Conduct

### Our Pledge

We pledge to make participation in our project a harassment-free experience for everyone, regardless of age, body size, disability, ethnicity, gender identity and expression, level of experience, nationality, personal appearance, race, religion, or sexual identity and orientation.

### Our Standards

**Positive behavior includes:**
- Being respectful and inclusive
- Gracefully accepting constructive criticism
- Focusing on what's best for the community
- Showing empathy towards others

**Unacceptable behavior includes:**
- Harassment, trolling, or derogatory comments
- Personal or political attacks
- Publishing others' private information
- Other conduct inappropriate in a professional setting

## 🙏 Thank You!

Your contributions make this project better for everyone. We appreciate your time and effort!

---

**Happy Contributing! 🎉**
