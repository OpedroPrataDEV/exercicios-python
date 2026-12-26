livros=['1984','Dom Casmurro','O Pequeno Príncipe','O Hobbit','Orgulho e Preconceito']
for titulo in livros:
    if titulo=='O Hobbit':
        print(f'Livro encontrado: {titulo}')
        break
    else:
        print(f'-{titulo}')