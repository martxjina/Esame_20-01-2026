import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._artists_list = []
        self.load_all_artists()

        self._lista_artisti_filtrata = []
        self._dizionario_artisti_filtrato = {}

    def load_all_artists(self):
        self._artists_list = DAO.get_all_artists()
        print(f"Artisti: {self._artists_list}")

    def load_artists_with_min_albums(self, min_albums):
        self._lista_artisti_filtrata = []
        self._dizionario_artisti_filtrato = {}
        self._lista_artisti_filtrata = DAO.get_all_artisti_filtrati(min_albums)
        for a in self._lista_artisti_filtrata:
            self._dizionario_artisti_filtrato[a.id] = a
        return self._lista_artisti_filtrata

    def build_graph(self, min_albums):
        self._graph.clear()
        nodi = self.load_artists_with_min_albums(min_albums)
        self._graph.add_nodes_from(nodi)

        archi = DAO.get_all_edges()
        for arco in archi:
            a1, a2, peso = arco
            arco1 = self._dizionario_artisti_filtrato.get(a1)
            arco2 = self._dizionario_artisti_filtrato.get(a2)
            if arco1 is not None and arco2 is not None:
                self._graph.add_edge(arco1, arco2, weight=peso)
        return self._graph


