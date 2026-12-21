from configparser import ConfigParser
from pathlib import Path


class PropertyUtil:
    @staticmethod
    def get_settings():
        settings = ConfigParser(interpolation=None)
        settings.read(Path(__file__).resolve().parent.parent / "config" / "config.ini")
        return settings

    @staticmethod
    def get_connection_string():
        db = PropertyUtil.get_settings()["database"]
        host = db["hostname"]
        server = f"{host},{db['port']}" if db["port"] else host
        auth = "Trusted_Connection=yes;" if db["trusted_connection"].lower() == "yes" else (
            f"UID={db['username']};PWD={{{db['password'].replace('}', '}}')}}};"
        )
        return (f"DRIVER={{{db['driver']}}};SERVER={server};"
                f"DATABASE={db['database']};{auth}Encrypt=yes;TrustServerCertificate=yes;")
