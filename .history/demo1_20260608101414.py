# -*- coding: utf-8 -*-
from pathlib import Path

from data_io.demo_data_loader import load_corridor, load_calibrated_movement_curves
from models.net_model import update_network_prediction
from plot.draw_ts import corridor_time_space_diagram

# =====================================================================
# HÀM QUÉT TỰ ĐỘNG: Lục lọi toàn bộ dữ liệu để ép giảm 10% tốc độ
# =====================================================================
def giam_toc_do(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ['speed', 'ffs', '_speed', '_ffs'] and isinstance(v, (int, float)):
                obj[k] = v * 0.9
            else:
                giam_toc_do(v)
    elif isinstance(obj, list):
        for item in obj:
            giam_toc_do(item)
    elif hasattr(obj, '__dict__'):
        for k, v in vars(obj).items():
            if k in ['speed', 'ffs', '_speed', '_ffs'] and isinstance(v, (int, float)):
                setattr(obj, k, v * 0.9)
            else:
                giam_toc_do(v)
# =====================================================================

def main():
    tod_name = 'MD'
    output_path = Path('output1/demo1')
    output_path.mkdir(parents=True, exist_ok=True)

    # Load data
    corridor = load_corridor()
    movement_curve_dict = load_calibrated_movement_curves()

    # --- KÍCH HOẠT KỊCH BẢN 1 CỦA ĐỒ ÁN: TÀI XẾ CHẠY CHẬM ---
    giam_toc_do(movement_curve_dict)
    # --------------------------------------------------------

    # Draw probabilistic time-space diagram before optimization
    corridor_time_space_diagram(movement_curve_dict, tod_name, corridor,
                                output_path=output_path, prefix='before')

    # Apply optimal offsets
    offset_dict = {'61950324': 22, '62300620': -22, '62183487': 0,
                   '62344947': -20, '62344935': -20, '62355467': 0}
    update_network_prediction(movement_curve_dict, tod_name=tod_name,
                              offset_dict=offset_dict)

    # Draw probabilistic time-space diagram after optimization
    corridor_time_space_diagram(movement_curve_dict, tod_name, corridor,
                                output_path=output_path, prefix='after')


if __name__ == '__main__':
    main()