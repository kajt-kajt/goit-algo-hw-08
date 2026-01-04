"""
Є декілька мережевих кабелів різної довжини, 
їх потрібно об'єднати по два за раз в один кабель, використовуючи з'єднувачі, у порядку, 
який призведе до найменших витрат. Витрати на з'єднання двох кабелів дорівнюють їхній сумі довжин, 
а загальні витрати дорівнюють сумі з'єднання всіх кабелів.

Завдання полягає в тому, щоб знайти порядок об'єднання, який мінімізує загальні витрати.
"""

import heapq

def calculate_min_connection_expenses(lengths: list[int|float]) -> int|float:
    # let's copy incoming array, bad idea to modify it
    heap_array = lengths[:]
    heapq.heapify(heap_array)
    result = 0
    while len(heap_array) > 1:
        # according to task it is always makes sense to connect the minimum cables possible
        cable1 = heapq.heappop(heap_array)
        cable2 = heapq.heappop(heap_array)
        new_cable = cable1 + cable2
        result += new_cable
        heapq.heappush(heap_array, new_cable)
    return result

print(calculate_min_connection_expenses([1,1,2]))
