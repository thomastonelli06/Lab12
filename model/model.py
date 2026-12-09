import networkx as nx

from database import dao
from database.dao import DAO
from model.rotta import Rotta


class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # TODO
        self.G = nx.Graph()
        self.min = None
        self.max = None
        self.lista_pesi = []




    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # TODO
        self.G.clear()
        self.min = None
        self.max = None
        self.lista_pesi = []
        dao = DAO()
        magazzini = dao.get_magazzini()
        rotte = dao.get_rotte(year)

        for rotta in rotte.values():
            dist = float(rotta.distanza)

            if rotta.tipo_strada == "autostrada":
                peso = dist * 1
            elif rotta.tipo_strada == "statale":
                peso = dist * 1.5
            else:
                peso = dist * 2

            if self.min is None or peso < self.min:
                self.min = peso
            if self.max is None or peso > self.max:
                self.max = peso

            self.lista_pesi.append(peso)

            self.G.add_edge(rotta.id_magazzino1, rotta.id_magazzino2, weight = peso)




    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO
        return self.min, self.max



    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # TODO

        minori = 0
        maggiori = 0
        '''
        for peso in self.lista_pesi:
            if peso < soglia:
                minori+= 1
            else: maggiori+= 1

        return minori, maggiori
        '''
        for mag1, mag2, dati in self.G.edges(data=True):
            peso = dati['weight']
            if peso < soglia:
                minori += 1

            if peso > soglia:
                maggiori += 1

        return minori, maggiori





    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
    def ricorsione(self, lista_cammino : list, peso_attuale, soglia):
        soglia = float(soglia)
        peso_attuale = float(peso_attuale)
        ultimo_nodo = lista_cammino[-1]

        if len(lista_cammino) == 3: #possom fermarmi a 2 archi pk tanto se aggiungo archi peso sicuramente aumenta continuando su quei primi 3 nodi.
            if peso_attuale is None or peso_attuale < self.peso_migliore:
                self.peso_migliore = peso_attuale
                self.cammino_migliore = lista_cammino.copy()

                return
        else:
            for vicino in self.G.neighbors(ultimo_nodo):
                if vicino not in lista_cammino:
                    peso = float(self.G[ultimo_nodo][vicino]["weight"])
                    if peso > soglia:
                        lista_cammino.append(vicino)
                        peso_attuale += peso
                        self.ricorsione(lista_cammino, peso_attuale, soglia)

                        lista_cammino.pop()



    def cammino_minimo(self,soglia):
        self.cammino_migliore = []
        self.peso_migliore = None

        for magazzino in self.G.nodes():
            self.ricorsione([magazzino], 0, soglia)

        return self.cammino_migliore


