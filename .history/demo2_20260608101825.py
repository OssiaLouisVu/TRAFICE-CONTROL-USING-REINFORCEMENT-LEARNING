# -*- coding: utf-8 -*-
from pathlib import Path

from data_io.demo_data_loader import load_corridor, load_calibrated_movement_curves
from models.net_model import update_network_prediction
from plot.draw_ts import corridor_time_space_diagram

# =====================================================================
# HÀM QUÉT TỰ ĐỘNG: Lục lọi toàn bộ dữ liệu để ép Kịch bản 2 (Trời mưa)
# Giảm 20% năng lực xả xe và thiết lập hệ số nhát tay của tài xế
# =====================================================================
def giam_nang_luc(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ['capacity', 'cap', 'q_max', 'saturation_flow'] and isinstance(v, (int, float)):
                obj[k] = v * 0.8  # Ép giảm 20% năng lực xả xe
            elif k == 'coef':
                obj[k] = 3.0      # Thiết lập hệ số mô phỏng độ trễ thực tế
            else:
                giam_nang_luc(v)
    elif isinstance(obj, list):
        for item in obj:
            giam_nang_luc(item)
    elif hasattr(obj, '__dict__'):
        for k, v in vars(obj).items():
            if k in ['capacity', 'cap', 'q_max', 'saturation_flow'] and isinstance(v, (int, float)):
                setattr(obj, k, v * 0.8)
            elif k == 'coef':
                setattr(obj, k, 3.0)
            else:
                giam_nang_luc(v)
# =====================================================================

def main():
    tod_name = 'MD'
    output_path = Path('output1/demo1')
    output_path.mkdir(parents=True, exist_ok=True)

    # Load data
    corridor = load_corridor()
    movement_curve_dict = load_calibrated_movement_curves()

    # --- KÍCH HOẠT KỊCH BẢN 2 CỦA ĐỒ ÁN: TRỜI MƯA ---
    giam_nang_luc(movement_curve_dict)
    # --------------------------------------------------------

    # Draw probabilistic time-space diagram before optimization
    corridor_time_space_diagram(movement_curve_dict, tod_name, corridor,
                                output_path=output_path, prefix='before_KB2')

    # Apply optimal offsets
    offset_dict = {'61950324': 22, '62300620': -22, '62183487': 0,
                   '62344947': -20, '62344935': -20, '62355467': 0}
    update_network_prediction(movement_curve_dict, tod_name=tod_name,
                              offset_dict=offset_dict)

    # Draw probabilistic time-space diagram after optimization
    corridor_time_space_diagram(movement_curve_dict, tod_name, corridor,
                                output_path=output_path, prefix='after_KB2')


if __name__ == '__main__':
    main()