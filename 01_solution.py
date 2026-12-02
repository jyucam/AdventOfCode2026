import pandas as pd
import numpy as np

data = pd.read_csv('01_input.txt', header = None)

array = np.array(data).flatten()
array = np.sort(array)

current_no = array[0]
current_cnt = 0

max_cnt_1 = 0
max_cnt_2 = 0
max_cnt_3 = 0

max_idx_1 = 0
max_idx_2 = 0
max_idx_3 = 0

for e in array:
    if e != current_no:
        if current_cnt > max_cnt_1:
            max_cnt_1, max_cnt_2, max_cnt_3 = current_cnt, max_cnt_1, max_cnt_2
            max_idx_1, max_idx_2, max_idx_3 = current_no, max_idx_1, max_idx_2
        elif current_cnt > max_cnt_2:
            max_cnt_2, max_cnt_3 = current_cnt, max_cnt_2
            max_idx_2, max_idx_3 = current_no, max_idx_2
        elif current_cnt > max_cnt_3:
            max_cnt_3 = current_cnt
            max_idx_3 = current_no
        current_no = e
        current_cnt = 0

    current_cnt += 1

print('Maximum IDs: ', max_idx_1, max_idx_2, max_idx_3, 'Product:', max_idx_1*max_idx_2*max_idx_3)

current_no = array[0]
current_cnt = 0

min_cnt_1 = len(array)
min_cnt_2 = len(array)
min_cnt_3 = len(array)

min_idx_1 = array[0]
min_idx_2 = array[0]
min_idx_3 = array[0]

for e in array:
    if e != current_no:
        if current_cnt < min_cnt_1:
            min_cnt_1, min_cnt_2, min_cnt_3 = current_cnt, min_cnt_1, min_cnt_2
            min_idx_1, min_idx_2, min_idx_3 = current_no, min_idx_1, min_idx_2
        elif current_cnt < min_cnt_2:
            min_cnt_2, min_cnt_3 = current_cnt, min_cnt_2
            min_idx_2, min_idx_3 = current_no, min_idx_2
        elif current_cnt < min_cnt_3:
            min_cnt_3 = current_cnt
            min_idx_3 = current_no
        current_no = e
        current_cnt = 0

    current_cnt += 1

print('Minimum IDs: ', min_idx_1, min_idx_2, min_idx_3, 'Product:', min_idx_1*min_idx_2*min_idx_3)