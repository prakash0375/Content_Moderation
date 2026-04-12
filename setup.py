from setuptools import setup, find_packages

setup(
    name="content_moderation",
    version="1.0.0",
    packages=find_packages(include=["environment", "environment.*"]),
)