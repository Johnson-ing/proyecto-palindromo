from src.palindrome import es_palindromo

def test_palindromo_simple():
    assert es_palindromo("reconocer") == True

def test_no_palindromo():
    assert es_palindromo("casa") == False

def test_palindromo_con_mayusculas():
    assert es_palindromo("Reconocer") == True

def test_palindromo_con_espacios():
    assert es_palindromo("anita lava la tina") == True

def test_palindromo_con_puntuacion():
    assert es_palindromo("¡Anita, lava la tina!") == True