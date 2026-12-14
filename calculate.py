from decimal import Decimal,getcontext
getcontext().prec=40
print('| Алфавит и длина | Комбинаций | 10⁴/с, лет | 10⁶/с, лет |')
print('|---|---|---|---|')
for a,length in [(26,8),(62,8),(62,12),(62,16),(10,8)]:
    count=a**length
    years1=Decimal(count)/Decimal(10000*365.25*86400)
    years2=Decimal(count)/Decimal(1000000*365.25*86400)
    print(f'|{a}^{length}|{count}|{years1:.9g}|{years2:.9g}|')
assert 26**8==208827064576 and 62**8==218340105584896 and 10**8==100000000
print('Время полного перебора; среднее при равномерном случайном секрете примерно вдвое меньше. Для 8 цифр: 10000 с при 10⁴/с и 100 с при 10⁶/с.')
