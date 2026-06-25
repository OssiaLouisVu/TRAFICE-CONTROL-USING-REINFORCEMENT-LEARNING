# -*- coding: utf-8 -*-
import pickle
import pprint

# Trỏ đích danh vào file của Hà Nội
pickle_filepath = 'data/demo/hanoi_traffic_network.pickle'
output_filepath = 'hn1_network_readable.txt'

try:
    with open(pickle_filepath, 'rb') as f:
        data = pickle.load(f)
        
    with open(output_filepath, 'w', encoding='utf-8') as out:
        if hasattr(data, '__dict__'):
            pprint.pprint(vars(data), stream=out, indent=4)
        else:
            pprint.pprint(data, stream=out, indent=4)
    print(f"✅ Đã giải mã đúng file Hà Nội ra tệp: {output_filepath}")
except Exception as e:
    print(f"❌ Lỗi: {e}")
