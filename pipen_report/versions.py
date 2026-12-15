"""Provides pipen and pipen-report versions"""

from importlib.metadata import PackageNotFoundError, version as _pkg_version

try:
    pipen_version = _pkg_version("pipen")
except PackageNotFoundError:  # pragma: no cover
    from pipen import __version__ as pipen_version

# pipen-report version
__version__ = "1.3.5"

version_str = f"""
    <a href="https://github.com/pwwang/pipen" target="_blank">
        pipen v{pipen_version}
    </a> and
    <a href="https://github.com/pwwang/pipen-report" target="_blank">
        pipen-report v{__version__}
    </a>
"""
