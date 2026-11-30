import importlib
import os
import sys
import unittest
from unittest.mock import patch


class FakeResult:
    def fetchone(self):
        return ("PostgreSQL test version",)


class FakeConnection:
    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def execute(self, statement):
        return FakeResult()


class FakeEngine:
    def connect(self):
        return FakeConnection()


class DatabaseConnectionTests(unittest.TestCase):
    module_name = "database.db_connection"

    def load_connection_module(self, settings):
        with patch.dict(os.environ, settings, clear=True):
            with patch("dotenv.load_dotenv"):
                with patch(
                    "sqlalchemy.create_engine",
                    return_value=FakeEngine()
                ):
                    with patch("builtins.print"):
                        if self.module_name in sys.modules:
                            return importlib.reload(
                                sys.modules[self.module_name]
                            )
                        return importlib.import_module(self.module_name)

    def test_neon_url_uses_psycopg_preserves_query_and_requires_tls(self):
        module = self.load_connection_module({
            "DATABASE_URL": (
                "postgresql://user:pass@db.example/neondb"
                "?application_name=ipl_ai"
            )
        })

        self.assertEqual(module.DATABASE_URL.drivername, "postgresql+psycopg")
        self.assertEqual(module.DATABASE_URL.query["sslmode"], "require")
        self.assertEqual(
            module.DATABASE_URL.query["application_name"],
            "ipl_ai"
        )

    def test_neon_url_rejects_ssl_modes_that_allow_plaintext(self):
        with self.assertRaisesRegex(ValueError, "requires TLS"):
            self.load_connection_module({
                "DATABASE_URL": (
                    "postgresql://user:pass@db.example/neondb"
                    "?sslmode=prefer"
                )
            })

    def test_component_settings_remain_supported(self):
        module = self.load_connection_module({
            "DB_HOST": "localhost",
            "DB_PORT": "5432",
            "DB_NAME": "ipl",
            "DB_USER": "user",
            "DB_PASSWORD": "pass",
            "DB_SSLMODE": "require",
        })

        self.assertEqual(module.DATABASE_URL.drivername, "postgresql+psycopg")
        self.assertEqual(module.DATABASE_URL.host, "localhost")
        self.assertEqual(module.DATABASE_URL.query["sslmode"], "require")


if __name__ == "__main__":
    unittest.main()
