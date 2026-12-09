import networkx as nx

from database import dao
from database.dao import DAO


class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # TODO
        self.graph = nx.Graph()



    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # TODO
        self.graph.clear()
        magazzini = dao.DAO.get_magazzini()
        rotte = dao.DAO.get_rotte(year)
        for magazzino in magazzini:
            self.graph.add_node(magazzino)
        for rotta in rotte:
            dist = rotta['distanza']

            if rotta["tipo_strada"] == "autostrada":
                peso = dist * 1
            elif rotta["tipo_strada"] == "statale":
                peso = dist * 1.5
            else:
                peso = dist * 2
            self.graph.add_edge(rotta["id_magazzino1"], rotta["id_magazzino2"], weight = peso)

            print("Numero nodi:", self.graph.number_of_nodes())
            print("Numero archi:", self.graph.number_of_edges())

            print("Archi e pesi:")
            for magazzino1, magazzino2, dati in self.graph.edges(data=True):
                print(magazzino1, magazzino2, dati)



    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO


    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # TODO

    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
