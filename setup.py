from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(name="Multi-AI-AgentSystem",
      version="0.1",
      author="Koti",
      packages=find_packages(),
      install_requires = requirements)