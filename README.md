# PyPI Name Checker

[![PyPI version](https://badge.fury.io/py/pypi-name-checker.svg)](https://pypi.org/project/pypi-name-checker/)
[![Downloads](https://pepy.tech/badge/pypi-name-checker)](https://pepy.tech/project/pypi-name-checker)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Check if your package name is available on PyPI, npm, and GitHub in seconds!**

Perfect for developers publishing new packages - avoid naming conflicts before you publish.

## ✨ Features

- 🚀 **Fast**: Check all 3 platforms in parallel
- 🎨 **Beautiful**: Rich terminal output with colors and emojis
- 📊 **Detailed**: See download stats, stars, and URLs
- 💡 **Smart**: Suggests alternatives if your name is taken
- 🔧 **CLI & Library**: Use from command line or in your Python code

## 📦 Installation

```bash
pip install pypi-name-checker
```

## 🚀 Quick Start

### Command Line

Check a single name:
```bash
pypi-check mypackage
```

Check multiple names:
```bash
pypi-check pkg1 pkg2 pkg3
```

Get alternative suggestions:
```bash
pypi-check mypackage --suggest
```

### Python API

```python
from pypi_name_checker import NameChecker

checker = NameChecker()
result = checker.check("mypackage")

print(f"PyPI: {'✅ Available' if result.pypi_available else '❌ Taken'}")
print(f"npm: {'✅ Available' if result.npm_available else '❌ Taken'}")
print(f"GitHub: {'✅ Available' if result.github_available else '❌ Taken'}")

# Get suggestions if taken
if not result.is_fully_available:
    suggestions = checker.suggest_alternatives("mypackage")
    print(f"Try these: {suggestions}")
```

## 📖 Usage

### CLI Options

```bash
usage: pypi-check [-h] [-s] [-n NUM_SUGGESTIONS] [--no-details] [--timeout TIMEOUT] [-v] names [names ...]

Check if your package name is available on PyPI, npm, and GitHub

positional arguments:
  names                 Package name(s) to check

options:
  -h, --help            show this help message and exit
  -s, --suggest         Suggest alternative names if taken
  -n NUM_SUGGESTIONS    Number of alternative suggestions (default: 5)
  --no-details          Hide detailed information
  --timeout TIMEOUT     Request timeout in seconds (default: 10)
  -v, --version         show program's version number and exit
```

### Examples

**Check if "flask" is available:**
```bash
$ pypi-check flask

Checking availability for: flask

╭─────────────────── Checking: flask ────────────────────╮
│ Platform │      Status      │                Details │
├──────────┼──────────────────┼────────────────────────┤
│ PyPI     │    ❌ Taken      │ 📊 45,234,567 downloads│
│          │                  │ https://pypi.org/...   │
│ npm      │    ❌ Taken      │ https://npmjs.com/...  │
│ GitHub   │    ❌ Taken      │ ⭐ 12,345 stars        │
╰──────────┴──────────────────┴────────────────────────╯

╭──────────────────────────────────────────────────────╮
│ ❌ This name is taken on all platforms               │
╰──────────────────────────────────────────────────────╯
```

**Check with suggestions:**
```bash
$ pypi-check myamazingpackage --suggest

✨ Available alternatives:
  • myamazingpackage-py
  • myamazingpackage-python
  • myamazingpackage-lib
  • myamazingpackage-utils
  • myamazingpackage-tools
```

**Check multiple names:**
```bash
$ pypi-check pkg1 pkg2 pkg3

╭───────────── Name Availability Check Results ──────────────╮
│ Name │ PyPI          │ npm           │ GitHub        │ Score │
├──────┼───────────────┼───────────────┼───────────────┼───────┤
│ pkg1 │ ✅ Available  │ ❌ Taken      │ ✅ Available  │  2/3  │
│ pkg2 │ ❌ Taken      │ ❌ Taken      │ ❌ Taken      │  0/3  │
│ pkg3 │ ✅ Available  │ ✅ Available  │ ✅ Available  │  3/3  │
╰──────┴───────────────┴───────────────┴───────────────┴───────╯
```

## 🎯 Why Use This?

**Before publishing to PyPI:**
- ✅ Verify your package name isn't already taken
- ✅ Check npm and GitHub availability for cross-platform projects
- ✅ Get smart suggestions for alternative names
- ✅ See popularity stats for existing packages

**Perfect for:**
- 📦 Package maintainers
- 🚀 Open source developers
- 🏢 Companies publishing internal packages
- 🎓 Students learning package development

## 🤝 Contributing

Contributions welcome! This project is part of [After Dark Systems](https://afterdarksys.com)' open-source initiative.

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

MIT License - see [LICENSE](LICENSE) for details.

## 🔗 Links

- **PyPI**: https://pypi.org/project/pypi-name-checker/
- **GitHub**: https://github.com/afterdarksys/pypi-name-checker
- **Issues**: https://github.com/afterdarksys/pypi-name-checker/issues
- **After Dark Systems**: https://afterdarksys.com
- **More Packages**: https://pypi.org/user/afterdarksys/

## ⭐ Star Us!

If you find this tool useful, please star the repository on GitHub!

---

**Made with ❤️ by [After Dark Systems](https://afterdarksys.com)**

**Check out our other 12+ production-ready Python packages:** https://pypi.org/user/afterdarksys/
