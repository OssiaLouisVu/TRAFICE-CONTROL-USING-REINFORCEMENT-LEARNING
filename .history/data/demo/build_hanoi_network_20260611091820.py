# -*- coding: utf-8 -*-
import pickle

# Import các bản thiết kế (Class) từ mã nguồn của bạn
from mtldp.meta.TrafficNetwork.Network import Network
from mtldp.meta.TrafficNetwork.BoundingBox import BoundingBox
from mtldp.meta.TrafficNetwork.Arterial import Arterial
from mtldp.meta.TrafficNetwork.Segment import Segment
from mtldp.meta.TrafficNetwork.OsmWay import OsmWay

def build_hanoi_network():
    print("Đang khởi tạo mạng lưới giao thông Hà Nội (Quận Hoàn Kiếm)...")
    
    # 1. KHỞI TẠO BẢN ĐỒ TRỐNG
    hanoi_net = Network()
    hanoi_net.city_id = 'hanoi'
    hanoi_net.region_name = 'hanoi_hoankiem'
    
    # 2. ĐÓNG KHUNG TỌA ĐỘ (BOUNDS) - Dữ liệu bạn vừa lấy từ OSM
    hanoi_bounds = BoundingBox()
    hanoi_bounds.max_lat = 21.0336   # Bắc
    hanoi_bounds.min_lat = 21.0210   # Nam
    hanoi_bounds.min_lon = 105.8452  # Tây
    hanoi_bounds.max_lon = 105.8610  # Đông
    hanoi_net.bounds = hanoi_bounds
    
    # 3. THÊM CÁC TRỤC ĐƯỜNG CHÍNH (ARTERIALS)
    # Hôm nay bạn làm 1 đường trước, hôm sau làm thêm đường khác cứ viết tiếp vào đây
    hanoi_net.arterials = {
        'Hai Ba Trung': Arterial(),
        # 'Ly Thuong Kiet': Arterial(), # Bỏ comment khi bạn muốn làm thêm
        # 'Trang Tien': Arterial()
    }
    
    # 4. THÊM CHI TIẾT TỪNG ĐOẠN ĐƯỜNG (SEGMENTS & OSMWAY)
    # Ví dụ mô tả cấu trúc đường Hai Bà Trưng
    way_hai_ba_trung = OsmWay()
    way_hai_ba_trung.osm_tags = {
        'name': 'Hai Ba Trung',
        'highway': 'primary',
        'lanes': '4',          # Khai báo số làn xe
        'maxspeed': '40 km/h',
        'oneway': 'yes'
    }
    
    seg_hbt_01 = Segment()
    seg_hbt_01.segment_id = 'HBT_SEG_001'
    seg_hbt_01.osm_way = way_hai_ba_trung
    
    # Gắn đoạn đường vào mạng lưới
    hanoi_net.segments = {
        'HBT_SEG_001': seg_hbt_01
    }
    
    # 5. ĐÓNG GÓI RA FILE PICKLE
    output_filepath = 'data/demo/hanoi_traffic_network.pickle'
    with open(output_filepath, 'wb') as f:
        pickle.dump(hanoi_net, f)
        
    print(f"✅ Đã đóng gói thành công file không gian tại: {output_filepath}")

if __name__ == '__main__':
    build_hanoi_network()