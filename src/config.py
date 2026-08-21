from pathlib import Path

import yaml


def load_config() -> dict:
    """Reads the config.yml file and returns a dictionary containing config values"""

    src_folder = Path(__file__).parent.parent
    config_file = src_folder / "config.yml"

    with open(config_file, "r") as f:
        config_data = yaml.load(f, Loader=yaml.FullLoader)

    return config_data
