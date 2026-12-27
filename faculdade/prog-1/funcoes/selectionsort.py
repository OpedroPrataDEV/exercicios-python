def busca_menor(array):
    menor=array[0]
    menor_indice=0
    for i in range(1,len(array)):
        if array[i]<menor:
            menor=array[i]
            menor_indice=i
    return menor_indice


def selection_sort(array):
    novo_array=[]
    copia=list(array)
    for i in range(len(copia)):
        menor_indice=busca_menor(copia)
        novo_array.append(copia[menor_indice])
        copia.pop(menor_indice)
    return novo_array

if __name__=='__main__':
    lista=[9,20,13,68,11,98]
    print(f'Lista Original: {lista}')
    print(f'Lista Ordenada: {selection_sort(lista)}')
