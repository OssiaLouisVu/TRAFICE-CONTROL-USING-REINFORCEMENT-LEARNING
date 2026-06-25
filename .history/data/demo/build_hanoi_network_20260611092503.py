# -*- coding: utf-8 -*-
import pickle

from mtldp.meta.TrafficNetwork.Network import Network
from mtldp.meta.TrafficNetwork.BoundingBox import BoundingBox
from mtldp.meta.TrafficNetwork.Arterial import Arterial
from mtldp.meta.TrafficNetwork.Segment import Segment
from mtldp.meta.TrafficNetwork.OsmWay import OsmWay

def generate_hanoi_pickle():
    print("Đang khởi tạo cấu trúc mạng lưới giao thông Hà Nội...")
    
    # ĐÃ SỬA LỖI Ở ĐÂY: Truyền 'hanoi_hoankiem' trực tiếp vào ngoặc
    hanoi_net = Network('hanoi_hoankiem')
    hanoi_net.city_id = 'hanoi'
    
    # 2. Thiết lập Khung giới hạn tọa độ (Bounds)
    hanoi_bounds = BoundingBox()
    hanoi_bounds.max_lat = 21.0336   
    hanoi_bounds.min_lat = 21.0210   
    hanoi_bounds.min_lon = 105.8452  
    hanoi_bounds.max_lon = 105.8610  
    hanoi_net.bounds = hanoi_bounds
    
    # 3. Thiết lập các Trục đường chính (Arterials)
    hanoi_net.arterials = {
        'Hai Ba Trung': Arterial(),
        'Ly Thuong Kiet': Arterial(),
        'Dinh Tien Hoang': Arterial()
    }
    
    # 4. Thiết lập chi tiết đoạn đường và thuộc tính (Segments & OsmWay)
    way_hai_ba_trung = OsmWay()
    way_hai_ba_trung.osm_tags = {
        'name': 'Hai Ba Trung',
        'highway': 'primary',
        'lanes': '4',
        'maxspeed': '40 km/h',
        'oneway': 'yes'
    }
    
    seg_hbt_01 = Segment()
    seg_hbt_01.segment_id = 'HN_SEG_HBT_01'
    seg_hbt_01.osm_way = way_hai_ba_trung
    
    hanoi_net.segments = {
        'HN_SEG_HBT_01': seg_hbt_01
    }
    
    # 5. Danh sách các nút cửa ngõ (End nodes)
    hanoi_net.end_node_list = ['NODE_CUA_NAM', 'NODE_NHA_HAT_LON']
    
    # 6. Đóng gói toàn bộ cấu trúc thành file Pickle
    output_filepath = 'data/demo/hanoi_traffic_network.pickle'
    with open(output_filepath, 'wb') as f:
        pickle.dump(hanoi_net, f)
        
    print(f"✅ Đã mã hóa và lưu thành công file tại: {output_filepath}")

if __name__ == '__main__':
    generate_hanoi_pickle()