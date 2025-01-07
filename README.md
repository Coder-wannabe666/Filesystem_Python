Autor: Bartłomiej Chojnowski

Celem projektu jest skonstruowanie prostego systemu plików o strukturze drzewiastej.
W ramach tej struktury znajdują się foldery oraz pliki
Program umożliwia tworzenie/usuwanie/kopiowanie folderów i plików
Przechodzenie po strukturze drzewiastej
Wyświetlanie struktury drzewiastej
Podgląd plików
Pliki mają określony typ oraz rozmiar
Program umożliwia zliczenie liczby plików, folderów oraz całkowitego rozmiaru pliku w danym poddrzewie.

Klasa NoTypeError:
    Wywołuje wyjątek kiedy typ pliku nie jest podany

Klasa NoSizeError:
    Wywołuje wyjątek kiedy wielkość pliku nie jest podana

Klasa NegativeSizeError:
    Wywołuje wyjątek kiedy wielkość pliku jest ujemna

Klasa EmptyNameError:
    Wywołuje wyjątek kiedy nazwa pliku lub folderu jest pusta

Klasa NoFileError:
    Wywołuje wyjątek kiedy jakaś operacja wymaga podanego pliku a żaden nie został podany

Klasa ParentIsAFileError:
    Wywołuje wyjątek kiedy parentem jest obiekt klasy File

Klasa NotAFileError:
    Wywołuje wyjątek kiedy program spodziewał sie pliku a dostał na wejsciu folder

Klasa NotAFolderError:
    Wywołuje wyjątek kiedy program spodziewał sie folderu a dostał na wejsciu plik

Klasa Folder:
    Klasa tworząca folder w systemie plików

    Każda instancja klasy zawiera takie atrybuty jak:
        Lista plików pod tym folderem
        Jego parent
        Jego nazwa

    Klasa zawiera możliwości:
        Dodania oraz usuniecia z jej listy plików rzeczy
        Porównania róznych folderów
        Jego reprezentacja tekstowa
        Uzyskania z niego konkretnego elementu
        Uzyskania łancucha jego przodków

Klasa File:
    Klasa tworząca plik w systemie plików

    Każda instancja klasy zawiera takie atrybuty jak:
        Typ pliku
        Jego wielkość
        Jego nazwę
        Jego parenta

    Klasa zawiera możliwości:
        Porównania 2 plików
        Jego reprezentacji tekstowej

Klasa FileSystem:
    Klasa odpowiadająca za system plików

    Każda instancja klasy zawiera takie atrybuty jak:
        root

    Klasa zawiera możliwości:
        Stworzenia folderu w systemie plików
        Usunięcia folderu w systemie plików
        Stworzenia pliku w systemie plików
        Usunięcia pliku w systemie plików
        Skopiowania folderu w systemie plików
        Skopiowania pliku w systemie plików
        Pójścia w góre po strukturze
        Pójścia w dół po strukturze
        Policzenia liczby plików i folderów w danym poddrzewie
        Policzenia sumy wagi plików w danym poddrzewie
        Wyświetlenia poddrzewa

Instrukcja Użytkownika:
    Po każdej akcji kliknij enter

    Jeśli chcesz pójść w góre po strukturze, wcisnij 1

    Jesli chcesz pójść w dół po strukturze wciśnij 2

        Wpisz nazwe folderu po którym chcesz pójść w dół

    Jeśli chcesz dodać nowy folder wciśnij 3
        Wciśnij 1
            Wpisz nazwę nowego folderu

    Jeśli chcesz usunąć istniejący folder wciśnij 3
        Wciśnij 2
            Wpisz nazwę tego folderu

    Jeśli chcesz skopiować istniejący folder wciśnij 3
        Wcisńij 3
            Wpisz nazwę folderu który chcesz skopiować
            Wpisz pod jaką nazwą chcesz zapisać folder

    Jeśli chcesz dodać nowy plik wciśnij 4
        Wciśnij 1
            Wpisz nazwę nowego pliku
                Wpisz wielkość pliku w B
                    Wpisz typ pliku

    Jeśli chcesz usunąć istniejący plik wciśnij 4
        Wciśnij 2
            Wpisz nazwę tego pliku

    Jeśli chcesz skopiować istniejący plik wciśnij 4
        Wcisńij 3
            Wpisz nazwę pliku który chcesz skopiować
            Wpisz pod jaką nazwą chcesz zapisać plik

    Jeśli chcesz wyświetlić strukturę drzewiastą kliknij 5

    Jeśli chcesz policzyć ilość plików i folderów w poddrzewie kliknij 6

    Jeśli chcesz policzyć całkowitą wagę plików w poddrzewie kliknij 7

    Jeśli chcesz opuścic program kliknij 8

Refleksja:
    Udało sie wykonać strukturę drzewiastą zgodną z zadanym zadaniem

    Nieprzewidzianymi przeszkodami były głównie błedy rekursji, max depth
    Udało sie je rozwiązać po długich godzinach stosując dodatkową metodę porównywania folderów w klasie Folder

    Pozostałe przeszkody polegały na obsłudze błędów

    W pierwszym planie na rozwiązanie problemu nie było klasy FileSystem którą dodałem w późniejszych commitach aby łatwiej reprezentować system plików z rootem
