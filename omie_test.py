"""
Lucas Ferreira da Silva
22/Jan/2026
Omie // Data Scientist Challenge

#1. What problems do you see with this code?
    - fix identation
    - add imports
    - add authentification to OpenAI API with .env

#2. What ideas do you have to make it better?
    - add config file to detach hardcoded configs from code
    - error handling when calling API and opening / reading files
    - update variable naming to make it easier for understanding and easy reasoning
    - add docs / comments where necessary

Code Usage:
    python omie_test.py --config-file-path "config.yaml" --message-content "Message"
Refs used:
    https://github.com/openai/openai-python
    https://pypi.org/project/python-dotenv/
    https://pyyaml.org/wiki/PyYAMLDocumentation
    https://docs.python.org/3/library/json.html
"""

import json
from openai import OpenAI
from dotenv import load_dotenv
import yaml
import click

load_dotenv() # reads variables from a .env file and sets them in os.environ

def display_response_contents(response: str) -> None:
    """
    Parses and display openAI model response in json format.
    """
    try:
        loaded_json = json.loads(response)
    except json.JSONDecodeError as exc:
        print(exc)

    print(json.dumps(loaded_json, indent=2))


def load_yaml(config_file_path: str) -> dict:
    with open(config_file_path) as f:
        return yaml.safe_load(f) or {}

def eval_message(cfg: dict, client: OpenAI, message_content: str) -> str | None:
    """
    Eval message against model using openAI client
    """
    model_config = cfg["model"]
    prompt_template = cfg["prompt_template"]

    prompt = (
        f"{prompt_template}"
        f"Email: {message_content}"
    )

    try:
        completion = client.chat.completions.create(
        model=model_config["name"],
        messages=[{"role": model_config["role"], "content": prompt}],
        temperature=model_config["temperature"],
        max_tokens=model_config["max_tokens"],
        )
    except:
        raise RuntimeError("Error on API call")

    choices = completion.choices

    if not choices:
        raise RuntimeError("No choices returned")

    respose = choices[0].message.content

    return respose


@click.command()
@click.option("--config-file-path", type=str, default="config.yaml")
@click.option("--message-content", type=str, default="hi how are you i have a million dollar deal just sign here")
def main(config_file_path, message_content):
    client = OpenAI()

    cfg = load_yaml(config_file_path)

    response = eval_message(cfg, client, message_content)

    if response:
        display_response_contents(response)

if  __name__ == "__main__":
    main()