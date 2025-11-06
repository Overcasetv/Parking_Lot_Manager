# Contributing to Parking Lot Manager

Thank you for considering contributing to the Parking Lot Manager project! 🚗

## How to Contribute

### Reporting Bugs

If you find a bug, please open an issue with:
- A clear description of the problem
- Steps to reproduce the issue
- Expected vs actual behavior
- Screenshots if applicable
- Your environment (OS, Python version)

### Suggesting Features

Feature requests are welcome! Please open an issue with:
- A clear description of the feature
- Why it would be useful
- Any implementation ideas you have

### Pull Requests

1. Fork the repository
2. Create a new branch (`git checkout -b feature/your-feature-name`)
3. Make your changes
4. Test your changes thoroughly
5. Commit with clear messages (`git commit -m 'Add: feature description'`)
6. Push to your fork (`git push origin feature/your-feature-name`)
7. Open a Pull Request

### Code Style

- Follow PEP 8 guidelines for Python code
- Use meaningful variable and function names
- Add comments for complex logic
- Keep functions focused and concise
- Update documentation as needed

### Testing

Before submitting a PR:
- Test all affected features
- Ensure the app launches without errors
- Check that forms validate correctly
- Verify database operations work as expected

### Development Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/parking-lot-manager.git
cd parking-lot-manager

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python3 gui_app.py
```

## Questions?

Feel free to open an issue for any questions about contributing!
