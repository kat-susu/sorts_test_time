import time
import sorts_test

'''
Худший случай для Quick и Insertion Sort - массив, отсортированный по убыванию
'''

def generate_worst_quick_insert(size):
    return [{"id": i} for i in range(size, 0, -1)]


'''
Худший случай для Merge Sort возникает при таком чередовании элементов, 
когда на каждом уровне рекурсии подмассивы требуют максимального количества сравнений для слияния.
Например, разделение, при котором один подмассив содержит только нечётные элементы,
а второй - только чётные. В отличие от двух других сортировок,
временная сложность в худшем случае остаётся O(n log n), такая же, как в лучшем и среднем случаях. 
'''

def generate_worst_merge(size):
    arr = [{"id": i} for i in range(1, size + 1)]
    
    def separate(a):
        if len(a) <= 1:
            return a
        left = [a[i] for i in range(0, len(a), 2)]
        right = [a[i] for i in range(1, len(a), 2)]
        return separate(left) + separate(right)
        
    return separate(arr)


def run_benchmark_for_size(size):
    algorithms = list(sorts_test._ALGORITHMS.keys())
    
    print(f"\n--- Тестирование для массива длиной {size} ---")
    
    for algo in algorithms:
        if algo == "merge":
            data_to_sort = generate_worst_merge(size)
        else:
            data_to_sort = generate_worst_quick_insert(size)
        
        start_time = time.time()
        sorts_test.sort(data_to_sort, by="id", algo=algo)
        end_time = time.time()
        
        execution_time = end_time - start_time
        
        print(f"Алгоритм: {algo}, размер: {size}, время: {execution_time:.6f} сек.")

def main():
    for size in [100, 500, 700]:
        run_benchmark_for_size(size)

if __name__ == "__main__":
    main()
