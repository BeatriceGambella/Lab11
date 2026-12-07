import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._nodes = {}
        self._edges = []

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G.clear()
        self._nodes = DAO.get_all_stazioni(year)  #dizionario di Stazioni
        self.G.add_nodes_from(self._nodes.values())  #aggiungo tutti i nodi disponibili
        self._edges = DAO.get_all_tratte(year)# lista di tratte
        #per ogni tratta tramite l'id prendo l'oggetto Stazione associato
        for tratta in self._edges:
            stazione1 = self._nodes[tratta.id_stazione1]
            stazione2 = self._nodes[tratta.id_stazione2]
            self.G.add_edge(stazione1, stazione2)   #aggiungo archi


    def get_nodes(self, anno):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes)

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return len(list(self.G.neighbors(node)))

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_recursive(start)

        return a

    #funzione che utilizza direttamente nx.bfs_tree di networkx
    def get_reachable_bfs_tree(self, start):
        albero = nx.bfs_tree(self.G, start)   #ottengo l'albero
        stazioni = list(albero.nodes)     #lista dei nodi dell'albero ottenuto
        if start in stazioni:
            stazioni.remove(start)  #rimuovo la stazione di partenza
        return stazioni

    #funzione che utilizza la ricorsione
    def get_reachable_recursive(self, start):
        stazioni_visitate = []
        self._ricorsione(start, stazioni_visitate)   #inizio della ricorsione
        if start in stazioni_visitate:
            stazioni_visitate.remove(start)   #rimuovo la stazione di partenza
        return stazioni_visitate

    def _ricorsione(self, visitata, stazioni_visitate):
        stazioni_visitate.append(visitata)   #ogni volta aggiungo la stazione vicina del ciclo precedente
        for vicino in self.G.neighbors(visitata):    #vengono iterate tutte le stazioni vicine
            #se la stazione non è ancora stata raggiunta viene richiamata la ricorsione con la stazione in questione
            if vicino not in stazioni_visitate:
                self._ricorsione(vicino, stazioni_visitate)
