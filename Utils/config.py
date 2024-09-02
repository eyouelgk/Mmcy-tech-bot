# src/utils/config.py
import yaml

def load_config():
    with open("config/config.yaml", "r") as file:
        return yaml.safe_load(file)

def load_secrets():
    with open("config/secrets.yaml", "r") as file:
        return yaml.safe_load(file)
