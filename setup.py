#!/usr/bin/env python3
"""
Bob - Your AI Development Companion
Setup script for unified Bob installation
"""

from setuptools import setup, find_packages
from pathlib import Path

readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

setup(
    name="bob-devmaster",
    version="1.0.0",
    description="Bob - Your AI Development Companion. An intelligent ecosystem that learns, debugs, and optimizes your code.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="DevMaster Team",
    author_email="devmaster@example.com",
    url="https://github.com/devmaster/bob",
    packages=find_packages(exclude=["tests", "tests.*", "examples"]),
    python_requires=">=3.10",
    install_requires=[
        "click>=8.0.0",
        "rich>=13.0.0",
        "gitpython>=3.1.0",
        "watchdog>=3.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=23.0.0",
            "ruff>=0.1.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "bobdev=bob.cli.main:cli",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Debuggers",
        "Topic :: Software Development :: Quality Assurance",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    keywords="ai development debugging optimization learning assistant",
    project_urls={
        "Bug Reports": "https://github.com/devmaster/bob/issues",
        "Source": "https://github.com/devmaster/bob",
        "Documentation": "https://github.com/devmaster/bob/blob/main/README.md",
    },
)
