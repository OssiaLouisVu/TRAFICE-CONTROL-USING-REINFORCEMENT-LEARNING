# -*- coding: utf-8 -*-
import pickle
import pprint

def main():
    # Đường dẫn tới tệp pickle của bạn
    pickle_filepath = 'data/demo/hanoi_traffic_network.pickle'
    output_filepath = 'hn-traffic_network_readable.txt'

    print(f"Đang đọc dữ liệu từ: {pickle_filepath} ...")
    
    try:
        # Mở và giải mã file pickle
        with open(pickle_filepath, 'rb') as data_file:
            network_data = pickle.load(data_file)
        
        # Mở file txt để lưu trữ kết quả dưới dạng văn bản
        with open(output_filepath, 'w', encoding='utf-8') as txt_file:
            # Nếu đối tượng có thuộc tính __dict__ (là các custom object như TrafficNetwork)
            if hasattr(network_data, '__dict__'):
                # Dùng pprint để trình bày lại cấu trúc dữ liệu cho dễ nhìn
                pprint.pprint(vars(network_data), stream=txt_file, indent=4)
            else:
                pprint.pprint(network_data, stream=txt_file, indent=4)
                
        print(f"✅ Đã giải mã thành công! Hãy mở file '{output_filepath}' để xem nội dung.")

    except ModuleNotFoundError as e:
        print(f"❌ Lỗi: Không tìm thấy module ({e}).")
        print("💡 Gợi ý: Bạn cần chạy script này bên trong môi trường ảo (virtual environment) và thư mục gốc của dự án để Python hiểu được cấu trúc class của file pickle.")
    except Exception as e:
        print(f"❌ Có lỗi xảy ra: {e}")

if __name__ == '__main__':
    main()