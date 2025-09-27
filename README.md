
# Snake Game (Python + Pygame)

Napisałem tę grę jako projekt w Pythonie, aby rozwinąć umiejętności w programowaniu obiektowym, pracy z biblioteką Pygame oraz stworzeniu gry opartej na klasycznych zasadach. Gra jest prostą wersją Snake, z różnymi poziomami trudności oraz obsługą dźwięków.

## Funkcje
- Gra w klasyczny Snake, gdzie kontrolujesz węża i musisz unikać zderzenia z krawędzią lub własnym ciałem.
- Po zjedzeniu jedzenia wąż rośnie, a prędkość gry zwiększa się.
- Możliwość wyboru poziomu trudności (wolny, średni, szybki).
- Dźwięki (jedzenie, game over) z możliwością ich wyłączenia.
- Wynik i poziom trudności wyświetlane na ekranie.
- Ekran końcowy z wynikiem i opcją ponownego rozpoczęcia gry lub wyjścia.

## Użyte technologie
- Python 3.10+
- Pygame (grafika, dźwięk, interakcje)
- Pygame Mixer (dźwięki w grze)
- Programowanie obiektowe
- Prosta logika gry, w tym zarządzanie ruchem węża, wykrywanie kolizji i generowanie jedzenia.

## Pliki
- `python.py` – logika gry i interfejs użytkownika
- `eat.wav` – dźwięk jedzenia (opcjonalny, plik dźwiękowy)
- `gameover.wav` – dźwięk końca gry (opcjonalny, plik dźwiękowy)

## Jak uruchomić
1. Sklonuj repozytorium:
   ```bash
   git clone
   cd snake-game
   ```

2. Sprawdź wersję Pythona (wymagany 3.10+):
   ```bash
   python --version
   ```

3. Zainstaluj bibliotekę Pygame (jeśli jeszcze nie jest zainstalowana):
   ```bash
   pip install pygame
   ```

4. Uruchom grę:
   ```bash
   python python.py
   ```

## Przykład działania
```
=== Wybierz poziom trudności ===
1 - Łatwy (wolny)
2 - Średni
3 - Trudny (szybki)
Wybierz poziom: 2

=== Snake ===
Wynik: 10  |  Poziom prędkości: 2
```

## Dlaczego ten projekt
Chciałem stworzyć grę, aby poćwiczyć Pythona i zapoznać się z biblioteką Pygame. Skupiłem się na prostych mechanikach gry i implementacji różnych poziomów trudności. Gra jest oparta na **programowaniu obiektowym**, co ułatwia dalszą rozbudowę, np. o nowe elementy gry, dodatkowe funkcje czy ulepszoną grafikę.

## Możliwe dalsze kroki
- Dodanie systemu punktacji online.
- Ulepszenie grafiki, np. za pomocą bitmap lub animacji.
- Dodanie nowych typów jedzenia i power-upów.
- Rozbudowanie logiki gry o tryb multiplayer.
- Przekształcenie gry w aplikację webową lub mobilną.
