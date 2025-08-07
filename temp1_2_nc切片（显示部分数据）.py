import netCDF4 as nc
import numpy as np


def read_nc_data(file_path, var_name, time_slice, rivid_slice):
    """
    读取NetCDF文件中指定变量的部分数据。

    参数:
    file_path: NetCDF文件路径
    var_name: 要读取的变量名
    time_slice: 时间维度的切片范围，例如 slice(0, 10) 表示前10个时间步
    rivid_slice: 河流ID维度的切片范围，例如 slice(0, 10) 表示前10个河流ID
    """
    # 打开NetCDF文件
    dataset = nc.Dataset(file_path, mode='r')

    # 检查变量是否存在
    if var_name not in dataset.variables:
        print(f"变量 {var_name} 不存在于文件中！")
        dataset.close()
        return

    # 获取变量
    var = dataset.variables[var_name]

    # 读取部分数据
    data = var[time_slice, rivid_slice]

    # 打印数据
    print(f"变量 {var_name} 的部分数据：")
    print(f"数据形状：{data.shape}")
    print(f"数据内容：\n{data}")

    # 关闭文件
    dataset.close()


# 文件路径
file_path = r"E:\ArcGIS_Project\2025.06.10_3h\output_pfaf_04_1979-2019_filtered_520.nc"

# 读取 Qout 变量的前10个时间步和前10个河流ID的数据
read_nc_data(file_path, var_name="Qout", time_slice=slice(0, 10), rivid_slice=slice(0, 10))