import numpy as np
import matplotlib.pyplot as plt
import os

def main():
    # 多个误差记录文件
    log_paths = [

        "./ep/error_log_PID1C2.npy",
        "./ep/error_log_MPPI.npy",
        
       
       
    ]
    
    # 每条曲线的标签（可自定义）
    labels = [
        "PID Controller",
        "MPPI-2D Controller",
        #"MPOPI Controller"
        #"VIMMPPI Controller"
    ]

    # 从第 N 帧开始计算平均误差
    N = 0

    plt.figure(figsize=(12, 5))

    for path, label in zip(log_paths, labels):
        if os.path.exists(path):
            error_list = np.load(path)
            avg_error = np.mean(error_list[N:])  # 第 N 帧之后的平均误差
            label_with_avg = f"{label} (mean={avg_error:.4f})"
            plt.plot(error_list, label=label_with_avg)
        else:
            print(f"Warning: {path} not found. Skipped.")

    # 图形美化
    plt.xlabel('Frame Index')
    plt.ylabel('Normalized Error')
    plt.title(f'Pixel Error Comparison (Mean from Frame {N})')
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()