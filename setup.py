from setuptools import setup, find_packages

setup(
    name="improved-ipmsm-nn-control",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "fastapi>=0.68.0",
        "uvicorn>=0.15.0",
        "numpy>=1.21.0",
        # Add other dependencies here
    ],
    python_requires=">=3.8",
)
