"""Setup script for pypi-name-checker."""
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="pypi-name-checker",
    version="1.0.0",
    author="After Dark Systems",
    author_email="info@afterdarksys.com",
    description="Check if your package name is available on PyPI, npm, and GitHub in seconds",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/afterdarksys/pypi-name-checker",
    project_urls={
        "Homepage": "https://github.com/afterdarksys/pypi-name-checker",
        "Repository": "https://github.com/afterdarksys/pypi-name-checker",
        "Issues": "https://github.com/afterdarksys/pypi-name-checker/issues",
    },
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Libraries",
        "Topic :: Utilities",
    ],
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.31.0",
        "rich>=13.0.0",
    ],
    entry_points={
        "console_scripts": [
            "pypi-check=pypi_name_checker.cli:main",
            "name-check=pypi_name_checker.cli:main",
        ],
    },
    keywords=["pypi", "npm", "github", "package", "name", "checker", "availability"],
    license="MIT",
)
