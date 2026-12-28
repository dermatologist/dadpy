from importlib.metadata import PackageNotFoundError, version

from .dadembedding import DadEmbedding
from .dadload import DadLoad
from .dadread import DadRead

try:
    dist_name = __name__
    __version__ = version(dist_name)
except PackageNotFoundError:
    __version__ = "unknown"
finally:
    del version, PackageNotFoundError
