"""Runner for the 4 December 2026 fresh search run (full time only, top 3)."""

from role_configs_04dec import CONFIGS_04DEC
from build_html import build_role


if __name__ == "__main__":
    for cfg in CONFIGS_04DEC:
        try:
            build_role(cfg)
            print(f"  OK: {cfg['folder']}")
        except Exception as e:
            print(f"  FAILED to build {cfg['folder']}: {e}")
