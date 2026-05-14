from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="insta-audit",
    version="1.0.0",
    author="Instagram Audit Tool",
    description="Comprehensive Instagram account audit and optimization tool",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/insta-audit",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Internet :: WWW/HTTP",
        "Development Status :: 4 - Beta",
    ],
    python_requires=">=3.9",
    entry_points={
        "console_scripts": [
            "insta-audit=insta_audit.cli:cli",
        ],
    },
    install_requires=[
        "requests>=2.31.0",
        "beautifulsoup4>=4.12.0",
        "selenium>=4.15.0",
        "python-dotenv>=1.0.0",
        "click>=8.1.7",
        "tabulate>=0.9.0",
        "pandas>=2.1.0",
        "nltk>=3.8.1",
        "instagrapi>=2.0.0",
        "colorama>=0.4.6",
        "tqdm>=4.66.0",
    ],
)
