
from setuptools import find_packages, setup

setup(
    name="kidney-disease-classification",
    version="0.0.1",
    author="Saksham",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
)
