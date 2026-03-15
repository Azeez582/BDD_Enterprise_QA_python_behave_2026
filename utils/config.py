import json
import os


class Config:

    def __init__(self):

        base_dir = os.getcwd()

        config_path = os.path.join(
            base_dir,
            "input-files",
            "config.json"
        )

        with open(config_path) as f:
            self.data = json.load(f)

    def get(self, key):

        return self.data.get(key)
    """
The get method takes a key as an argument and returns the corresponding value from the configuration data. It uses the get method 
of the dictionary to retrieve the value associated with the provided key. If the key does not exist in the configuration data,
it will return None.

#what is the purpose of this class?

#The purpose of the Config class is to read configuration data from a JSON file and provide a method to retrieve specific
#  configuration values using a key. This allows for easy management of configuration settings in a centralized location,
#  making it easier to maintain and update the configuration as needed.
"""