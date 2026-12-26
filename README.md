# Online Sales Analysis

## Opis projekta

Online Sales Analysis je Python projekat namenjen upravljanju proizvodima
i simulaciji kupovine u online prodavnici.

Projekat koristi objektno orijentisano programiranje (OOP) i Git za
upravljanje verzijama.

## Klase projekta

### Product

Klasa predstavlja pojedinacni proizvod i sadrzi:

- Naziv proizvoda (name)
- Cenu proizvoda (price)
- Kolicinu proizvoda (quantity)
- Metodu za prikaz informacija o proizvodu
- Metodu za azuriranje kolicine proizvoda

### ProductManager

Klasa sluzi za upravljanje dostupnim proizvodima.

Funkcionalnosti:

- Dodavanje proizvoda
- Prikaz svih proizvoda
- Racunanje ukupne vrednosti inventara
- Uklanjanje proizvoda prema nazivu

### Cart

Klasa predstavlja korpu kupca.

Funkcionalnosti:

- Dodavanje proizvoda u korpu
- Prikaz sadrzaja korpe
- Racunanje ukupnog iznosa za naplatu

Program nasumicno bira tri razlicita proizvoda iz inventara
i dodaje po jedan komad svakog proizvoda u korpu.

## Struktura projekta

- product.py - klasa Product
- product_manager.py - klasa ProductManager
- cart.py - klasa Cart
- main.py - glavni program
- .gitignore - lista datoteka koje Git ignorise
- README.md - dokumentacija projekta

## Pokretanje programa

Za pokretanje programa potreban je Python 3.

U terminalu izvrsiti naredbu:

    python main.py

## Git grane

- main
- add-product-removal
- add-cart-functionality

Tokom razvoja projekta koriscene su Git grane, commitovi,
spajanje grana i resavanje konflikata.

## Sigurnost podataka

Datoteka config.json i direktorijum screenshots ignorisani su
pomocu .gitignore datoteke i ne salju se na GitHub.

## Autor

Nevena Pejovic