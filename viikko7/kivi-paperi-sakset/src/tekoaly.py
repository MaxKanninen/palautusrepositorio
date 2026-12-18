SIIRROT = ("k", "p", "s")


class Tekoaly:
    def __init__(self):
        self._siirto = 0

    def anna_siirto(self):
        self._siirto = (self._siirto + 1) % len(SIIRROT)

        return SIIRROT[self._siirto]

    def aseta_siirto(self, siirto):
        # yksinkertainen tekoäly ei muista vastustajan siirtoja
        pass
