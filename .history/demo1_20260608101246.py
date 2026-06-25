# -*- coding: utf-8 -*-
from pathlib import Path

from data_io.demo_data_loader import load_corridor, load_calibrated_movement_curves
from models.net_model import update_network_prediction
from plot.draw_ts import corridor_time_space_diagram


def main():
    tod_name = 'MD'
    output_path = Path('output1/demo1')
    output_path.mkdir(parents=True, exist_ok=True)

    # Load data
    corridor = load_corridor()
    movement_curve_dict = load_calibrated_movement_curves()

    # =====================================================================
    # KỊCH BẢN 1 CỦA ĐỒ ÁN: GIẢM 10% TỐC ĐỘ LƯU THÔNG
    # Can thiệp vào dữ liệu ngay sau khi nạp để mô phỏng tài xế chạy chậm
    # =====================================================================
    for mov_id, curve in movement_curve_dict.items():
        # Trọng tâm xử lý: Tìm và giảm 10% giá trị vận tốc (nhân với 0.9)
        if hasattr(curve, 'speed'):
            curve.speed = curve.speed * 0.9
        elif hasattr(curve, 'ffs'):  # ffs = free flow speed
            curve.ffs = curve.ffs * 0.9
        elif isinstance(curve, dict):
            if 'speed' in curve:
                curve['speed'] = curve['speed'] * 0.9
            elif 'ffs' in curve:
                curve['ffs'] = curve['ffs'] * 0.9
    # =====================================================================

    # Draw probabilistic time-space diagram before optimization
    corridor_time_space_diagram(movement_curve_dict, tod_name, corridor,
                                output_path=output_path, prefix='before')

    # Apply optimal offsets (Cấu hình nhịp Làn sóng xanh)
    offset_dict = {'61950324': 22, '62300620': -22, '62183487': 0,
                   '62344947': -20, '62344935': -20, '62355467': 0}
    update_network_prediction(movement_curve_dict, tod_name=tod_name,
                              offset_dict=offset_dict)

    # Draw probabilistic time-space diagram after optimization
    corridor_time_space_diagram(movement_curve_dict, tod_name, corridor,
                                output_path=output_path, prefix='after')


if __name__ == '__main__':
    main()