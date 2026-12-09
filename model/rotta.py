from dataclasses import dataclass
from datetime import time

from model import magazzino


@dataclass
class Rotta:
    id : int
    id_magazzino1 : magazzino.Magazzino
    id_magazzino2 : magazzino.Magazzino
    distanza : float
    tipo_strada : str
    durata : time
    anno : int