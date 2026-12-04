"""Controlli sull'umidità relativa."""


def umidita_valida(h):
    """True se il valore è un'umidità relativa plausibile (0-100 %)."""
    return 0 <= h <= 100


def umidita_percentuale(h):
    return f"{h:.0f} %"
