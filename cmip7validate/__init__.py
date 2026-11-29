from importlib.metadata import version, PackageNotFoundError

try:
    __version__ = version("cmip7validate")
except PackageNotFoundError:
    # Package not installed (e.g. running from a raw source checkout)
    __version__ = "0.0.0+unknown"
