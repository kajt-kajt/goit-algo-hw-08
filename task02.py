"""
k_merge using heap queues
"""
import heapq

def merge_k_lists(lists: list[list]) -> list:
    heap_array = []
    result = []
    for a in lists:
        heapq.heappush(heap_array, (a[0], a[1:]))
    while len(heap_array) > 0:
        element, array = heapq.heappop(heap_array)
        result.append(element)
        if len(array) > 0:
            heapq.heappush(heap_array, (array[0], array[1:]))
    return result

