import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_create_graph(self, e):
        valore = self._view.txtNumAlbumMin.value

        try:
            n_alb = int(valore)
        except (ValueError, TypeError):
            self._view.create_alert("Inserire un numero intero valido per il numero di album.")
            return

        if n_alb <= 0:
            self._view.create_alert("Il numero fi album minimo deve essere maggiore di 0.")
            return

        try:
            grafo = self._model.build_graph(n_alb)
        except Exception as err:
            self._view.create_alert("Errore durante la creazione del grafo.")
            return

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Grafo creato: {grafo.number_of_nodes()} nodi (artisti), {grafo.number_of_edges()} archi"))

        # Popolo il dropdown
        artisti_grafo = sorted(list(grafo.nodes), key=lambda a: a.id)
        self._view.ddArtist.options = [
            ft.dropdown.Option(key=str(artista.id), text=artista.name)
            for artista in artisti_grafo
        ]

        self._view.ddArtist.value = None
        self._view.ddArtist.disabled = False
        self._view.btnArtistsConnected.disabled = False
        self._view.txtMinDuration.disabled = False
        self._view.txtMaxArtists.disabled = False
        self._view.btnSearchArtists.disabled = False

        self._view.update_page()

    def handle_connected_artists(self, e):
        pass


