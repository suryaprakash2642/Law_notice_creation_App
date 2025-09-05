from setuptools import setup, find_packages

setup(
    name="law-notice-creator",
    version="1.0.0",
    description="AI-powered legal notice creation application",
    author="Your Name",
    author_email="your.email@example.com",
    packages=find_packages(),
    install_requires=[
        "Flask>=3.0.0",
        "openai>=1.12.0",
        "reportlab>=4.0.4",
        "python-dotenv>=1.0.0",
        "uuid>=1.30"
    ],
    python_requires=">=3.8",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Legal Industry",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)
