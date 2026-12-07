from abc import ABC, abstractmethod


def lue_luku(lue_syote):
    try:
        return int(lue_syote())
    except ValueError:
        return 0


class KumottavaKomento(ABC):
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka = sovelluslogiikka
        self._lue_syote = lue_syote
        self._edellinen_arvo = 0

    def suorita(self):
        self._edellinen_arvo = self._sovelluslogiikka.arvo()
        self._muuta_arvoa()

    def kumoa(self):
        self._sovelluslogiikka.aseta_arvo(self._edellinen_arvo)

    @abstractmethod
    def _muuta_arvoa(self):
        pass


class Summa(KumottavaKomento):
    def _muuta_arvoa(self):
        self._sovelluslogiikka.plus(lue_luku(self._lue_syote))


class Erotus(KumottavaKomento):
    def _muuta_arvoa(self):
        self._sovelluslogiikka.miinus(lue_luku(self._lue_syote))


class Nollaus(KumottavaKomento):
    def _muuta_arvoa(self):
        self._sovelluslogiikka.nollaa()
