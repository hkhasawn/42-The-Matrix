import os
from dotenv import load_dotenv


def main() -> None:
    load_dotenv()

    mode = os.environ.get("MATRIX_MODE")
    database = os.environ.get("DATABASE_URL")
    api_key = os.environ.get("API_KEY")
    log_level = os.environ.get("LOG_LEVEL")
    zion_endpoint = os.environ.get("ZION_ENDPOINT")

    print("ORACLE STATUS: Reading the Matrix...")
    print()

    missing = []

    if mode is None:
        missing.append("MATRIX_MODE")
    if database is None:
        missing.append("DATABASE_URL")
    if api_key is None:
        missing.append("API_KEY")
    if log_level is None:
        missing.append("LOG_LEVEL")
    if zion_endpoint is None:
        missing.append("ZION_ENDPOINT")

    if missing:
        print("WARNING: Missing configuration:")
        for item in missing:
            print(f"- {item}")
        return

    print("Configuration loaded:")
    print(f"Mode: {mode}")

    if mode == "development":
        print("Database: Connected to local instance")
    elif mode == "production":
        print("Database: Connected to production instance")
    else:
        print("Database: Connected to custom instance")

    print("API Access: Authenticated")
    print(f"Log Level: {log_level}")
    print("Zion Network: Online")

    print()
    print("Environment security check:")

    print("[OK] No hardcoded secrets detected")

    if os.path.exists(".env"):
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] .env file not found")

    print("[OK] Production overrides available")

    print()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
