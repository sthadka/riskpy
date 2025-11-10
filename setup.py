"""Setup script for riskpy package."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="riskpy",
    version="1.0.0",
    author="StackRox",
    description="Python implementation of StackRox/ACS deployment risk calculation",
    long_description=long_description,
    long_description_content_type="text/markdown",
    # When installing from within riskpy directory, tell setuptools the package is in current dir
    packages=["riskpy"],
    package_dir={"riskpy": "."},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: System Administrators",
        "Topic :: Security",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "riskpy=riskpy.main:main",
        ],
    },
)

