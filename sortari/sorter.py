class GenericSorter:
    def __init__(self):
        pass
    def _compare(self,x,y, key, reverse):
        val_x = key(x) if key else x
        val_y = key(y) if key else y
        if not reverse:
            return val_x <= val_y
        else:
            return val_x >= val_y

    def sort(self,data,key=None,reverse=False, algorithm="merge"):
        lista= list(data)
        if algorithm == "merge":
            return self._merge_sort(lista, key, reverse)
        elif algorithm == "bingo":
            return self._bingo_sort(lista, key, reverse)
        return sorted(lista, key=key, reverse=reverse)

    def _merge_sort(self,lista, key, reverse):
        if len(lista) <=  1:
            return lista
        mijloc = len(lista) // 2
        stanga = self._merge_sort(lista[:mijloc], key, reverse)
        dreapta = self._merge_sort(lista[mijloc:], key, reverse)

        return self._merge(stanga, dreapta, key, reverse)

    def _merge(self,stanga,dreapta,key,reverse):
        rezultat= []
        i = j= 0
        while i < len(stanga) and j < len(dreapta):
            if self._compare(stanga[i],dreapta[j],key, reverse):
                rezultat.append(stanga[i])
                i+=1
            else:
                rezultat.append(dreapta[j])
                j+=1
        rezultat.extend(stanga[i:])
        rezultat.extend(dreapta[j:])
        return rezultat

    def _bingo_sort(self,lista, key, reverse):
        n = len(lista)
        if n<=1:
            return lista
        if key:
            bingo_val = key(lista[0])
        else:
            bingo_val = lista[0]
        next_val = bingo_val
        for i in range(1,n):
            if key:
                val_curenta = key(lista[i])
            else:
                val_curenta = lista[i]
            if not reverse:
                if val_curenta < bingo_val:
                    bingo_val = val_curenta
            else:
                if val_curenta > bingo_val:
                    bingo_val = val_curenta
        pos = 0
        while pos < n:
            start_pos = pos
            for i in range(start_pos,n):
                if key:
                    val_i = key(lista[i])
                else:
                    val_i = lista[i]
                if val_i == bingo_val:
                    lista[i],lista[pos] = lista[pos],lista[i]
                    pos +=1
                elif start_pos == pos or (not reverse and val_i < next_val) or (reverse and val_i > next_val):
                    if key:
                        val_pos_minus_1 = key(lista[pos-1])
                    else:
                        val_pos_minus_1 = lista[pos-1]
                    if val_i != val_pos_minus_1:
                        next_val = val_i
            bingo_val = next_val
        return lista