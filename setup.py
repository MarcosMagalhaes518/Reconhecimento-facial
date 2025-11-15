"""
Setup script para o sistema de reconhecimento facial
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="reconhecimento-facial",
    version="1.0.0",
    author="Marcos Magalhães",
    description="Sistema completo de detecção e reconhecimento facial em Python",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/MarcosMagalhaes518/Reconhecimento-facial",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering :: Image Recognition",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.7",
    install_requires=[
        "opencv-python>=4.8.1.78",
        "face-recognition>=1.3.0",
        "numpy>=1.24.0",
        "Pillow>=10.2.0",
    ],
)
