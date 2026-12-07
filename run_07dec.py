"""Runner for the 7 December 2026 manual request (Picnic Analytics graduate CV)."""

from role_configs_07dec import CONFIGS_07DEC
from build_html import build_role


if __name__ == "__main__":
    for cfg in CONFIGS_07DEC:
        try:
            build_role(cfg)
            print(f"  OK: {cfg['folder']}")
        except Exception as e:
            print(f"  FAILED to build {cfg['folder']}: {e}")
