"""Utilidades de texto compartidas por los repositorios."""

import unicodedata


def normalizar(texto):
    """Prepara un nombre para compararlo con otros sin que importe cómo se escribió.

    Pasa a minúsculas, quita las tildes y deja un solo espacio entre palabras.
    Así «Psíquico», «psiquico» y «PSÍQUICO » se consideran el mismo nombre.
    La ñ se conserva («Año» y «Ano» siguen siendo distintos).

    Parámetros:
        texto: nombre escrito por el usuario.

    Devuelve:
        El texto normalizado (solo para comparar, no para guardar).
    """
    texto = " ".join((texto or "").split()).casefold()
    descompuesto = unicodedata.normalize("NFD", texto)
    resultado = []
    for i, caracter in enumerate(descompuesto):
        es_tilde = unicodedata.category(caracter) == "Mn"
        es_virgulilla_de_n = caracter == "̃" and i > 0 and descompuesto[i - 1] == "n"
        if not es_tilde or es_virgulilla_de_n:
            resultado.append(caracter)
    return unicodedata.normalize("NFC", "".join(resultado))
