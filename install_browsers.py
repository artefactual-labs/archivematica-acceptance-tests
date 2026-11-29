#!/usr/bin/env python3
"""Install AMAUAT browsers and drivers under SELENIUM_DIR."""

import os
from pathlib import Path

from selenium.webdriver.common.selenium_manager import SeleniumManager

# Each tuple gives the Selenium Manager browser name followed by the browser
# and driver aliases on PATH.
BROWSERS = (
    ("chrome", "google-chrome", "chromedriver"),
    ("firefox", "firefox", "geckodriver"),
)


def main() -> None:
    selenium_dir = Path(os.environ["SELENIUM_DIR"])
    bin_dir = selenium_dir / "bin"
    bin_dir.mkdir(parents=True)
    cache_dir = selenium_dir / "cache"
    manager = SeleniumManager()

    for browser, browser_alias, driver_alias in BROWSERS:
        paths = manager.binary_paths(
            ["--browser", browser, "--cache-path", str(cache_dir)]
        )
        for name, key in (
            (browser_alias, "browser_path"),
            (driver_alias, "driver_path"),
        ):
            executable = Path(paths[key])
            if not executable.is_file() or not os.access(executable, os.X_OK):
                raise RuntimeError(
                    f"Selenium Manager did not install {name}: {paths[key]!r}"
                )
            alias = bin_dir / name
            alias.symlink_to(executable)
            # The target path includes the platform and the installed version.
            print(f"{alias} -> {executable}")


if __name__ == "__main__":
    main()
