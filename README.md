# Omie // Data Scientist Challenge – Results

**Author:** Lucas Ferreira da Silva
**Date:** 22 Jan 2026
**YouTube Video**: [https://youtu.be/caU0XnesTNA](https://youtu.be/caU0XnesTNA)


---

## Overview

This repository contains the results and improvements proposed for the Omie Data Scientist Challenge.
I tried to focus on making the code easier to read and use, expanding its functionality.

---

## Identified Problems in the Original Code

* Incorrect indentation affecting execution and readability
* Missing required imports
* No authentication handling for the OpenAI API
* Hardcoded parameters on the code

---

## Implemented / Proposed Improvements

* Added YAML config file to detach config from code
* Added `.env` for authentication at OpenAI API
* Improved variable naming for clarity
* Added error handling for:

  * API calls
  * File reading/parsing
* Added inline documentation and comments where needed

---

## Project Structure

* `omie_test.py`
  Main execution script

* `config.yaml`
  Centralized configuration (model, parameters, etc.)

* `.env`
  Environment variables (API keys, secrets)

* `requirements.txt`
  Python dependencies

---

## Installation & Configuration

### 1. Create and activate a virtual environment

conda create -n omie python=3.11 -y
conda activate omie

---

### 2. Install dependencies

pip install -r requirements.txt

---

### 3. Configure environment variables

Create a `.env` file at the project root with the following content:

OPENAI_API_KEY=your_api_key_here

---

### 4. Configure application settings

Edit `config.yaml` to adjust model parameters and runtime options.

---

## Usage

Run the script using:

python omie_test.py --config-file-path "config.yaml" --message-content "Message"

Arguments:

* `--config-file-path`: Path to the YAML configuration file
* `--message-content`: Input message sent to the API

---

## References

* OpenAI Python SDK
  [https://github.com/openai/openai-python](https://github.com/openai/openai-python)

* python-dotenv
  [https://pypi.org/project/python-dotenv/](https://pypi.org/project/python-dotenv/)

* PyYAML Documentation
  [https://pyyaml.org/wiki/PyYAMLDocumentation](https://pyyaml.org/wiki/PyYAMLDocumentation)

* Python JSON Library
  [https://docs.python.org/3/library/json.html](https://docs.python.org/3/library/json.html)

* Click Python package
  [https://click.palletsprojects.com/en/stable/](https://click.palletsprojects.com/en/stable/)
---
