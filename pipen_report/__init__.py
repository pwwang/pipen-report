"""Report generation system for pipen"""

__all__ = ["__version__"]


def __getattr__(name: str):
    # Imported lazily: pipen_report.versions resolves the installed pipen version
    # through importlib.metadata, which costs ~24ms at import time.
    if name == "__version__":
        from .versions import __version__

        globals()["__version__"] = __version__
        return __version__
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
