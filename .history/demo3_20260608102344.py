# -*- coding: utf-8 -*-
from pathlib import Path

from data_io.demo_data_loader import load_corridor, load_calibrated_movement_curves
from models.net_model import update_network_prediction
from plot.draw_ts import corridor_time_space_diagram

# =====================================================================
# HÀM QUÉT TỰ ĐỘNG: Lục lọi toàn bộ dữ liệu để ép Kịch bản 3 (Mất 1 làn)
# Tăng 50% mật độ xe kẹt (jam_density) do xe bị dồn vào ít làn đường hơn
# =====================================================================
def tang_mat_do(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ['jam_density', 'kj', '_jam_density'] and isinstance(v, (int, float)):
                obj[k] = v * 1.5  # Ép tăng 50% mật độ để tạo nút thắt cổ chai
            else:
                tang_mat_do(v)
    elif isinstance(obj, list):
        for item in obj:
            tang_mat_do(item)
    elif hasattr(obj, '__dict__'):
        for k, v in vars(obj).items():
            if k in ['jam_density', 'kj', '_jam_density'] and isinstance(v, (int, float)):
                setattr(obj, k, v * 1.5)
            else:
                tang_mat_do(v)
# =====================================================================

def main():
    tod_name = 'MD'
    output_path = Path('output3/demo3')
    output_path.mkdir(parents=True, exist_ok=True)

    # Load data
    corridor = load_corridor()
    movement_curve_dict = load_calibrated_movement_curves()

    # --- KÍCH HOẠT KỊCH BẢN 3 CỦA ĐỒ ÁN: MẤT 1 LÀN ĐƯỜNG ---
    tang_mat_do(movement_curve_dict)
    # --------------------------------------------------------

    # Draw probabilistic time-space diagram before optimization
    corridor_time_space_diagram(movement_curve_dict, tod_name, corridor,
                                output_path=output_path, prefix='before_KB3')

    # Apply optimal offsets
    offset_dict = {'61950324': 22, '62300620': -22, '62183487': 0,
                   '62344947': -20, '62344935': -20, '62355467': 0}
    update_network_prediction(movement_curve_dict, tod_name=tod_name,
                              offset_dict=offset_dict)

    # Draw probabilistic time-space diagram after optimization
    corridor_time_space_diagram(movement_curve_dict, tod_name, corridor,
                                output_path=output_path, prefix='after_KB3')


if __name__ == '__main__':
    main()