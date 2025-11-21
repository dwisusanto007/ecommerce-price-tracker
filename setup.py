"""Setup configuration for E-Commerce Price Tracker."""

from setuptools import setup, find_packages

setup(
    name="ecommerce-price-tracker",
    version="1.0.0",
    description="Automated price tracking for Indonesian e-commerce marketplaces",
    author="Your Name",
    packages=find_packages(),
    install_requires=[
        "selenium>=4.0.0",
        "pandas>=1.3.0",
        "openpyxl>=3.0.0",
        "hypothesis>=6.0.0",
        "pytest>=7.0.0",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "price-tracker=main:main",
        ],
    },
)
