import os

import sys

from spinner import SpinnerThread

from scrapper import PaniniShop, Comic, Searcher

if __name__ == '__main__':
    term = os.getenv('TERM_VAR', '');

    searcher = Searcher([
        PaniniShop()
    ])

    spinner = SpinnerThread()

    print(f"Searching for '{term}'... ", end='', flush=True)

    spinner.start()

    comics: list[Comic] = searcher.search(term)

    spinner.stop()

    spinner.join()

    if len(comics) == 0:
        print('\n\tNo Comics Found')

        sys.exit(0)
    
    print('\n[Comics]')

    for comic in comics:
        print(f'\t{comic}')
