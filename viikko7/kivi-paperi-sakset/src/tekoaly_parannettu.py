from collections import Counter, deque
from itertools import pairwise


# "Muistava tekoäly"
class TekoalyParannettu:
    def __init__(self, muistin_koko):
        # kun muisti täyttyy, deque unohtaa automaattisesti vanhimman siirron
        self._muisti = deque(maxlen=muistin_koko)

    def aseta_siirto(self, siirto):
        self._muisti.append(siirto)

    def anna_siirto(self):
        if len(self._muisti) < 2:
            return "k"

        viimeisin_siirto = self._muisti[-1]

        # siirrot, jotka vastustaja on aiemmin pelannut viimeisimmän siirtonsa jälkeen
        seuraavat = Counter(
            seuraava
            for edellinen, seuraava in pairwise(self._muisti)
            if edellinen == viimeisin_siirto
        )
        k, p, s = seuraavat["k"], seuraavat["p"], seuraavat["s"]

        # Tehdään siirron valinta esimerkiksi seuraavasti;
        # - jos kiviä eniten, annetaan aina paperi
        # - jos papereita eniten, annetaan aina sakset
        # muulloin annetaan aina kivi
        if k > p or k > s:
            return "p"
        if p > k or p > s:
            return "s"

        return "k"
