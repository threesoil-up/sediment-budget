import xarray as xr
import os

def inspect_nc_file(file_path):
    # 检查文件是否存在
    if not os.path.exists(file_path):
        print(f"错误: 文件 {file_path} 不存在")
        return

    # 尝试使用 netcdf4 引擎加载文件
    try:
        ds = xr.open_dataset(file_path, engine='netcdf4', chunks={'time': 1000})
        print(f"成功加载文件: {file_path}\n")
    except Exception as e:
        print(f"错误: 无法使用 netcdf4 引擎加载文件 {file_path}: {e}")
        try:
            # 尝试使用 h5netcdf 引擎加载文件
            ds = xr.open_dataset(file_path, engine='h5netcdf', chunks={'time': 1000})
            print(f"成功加载文件 (使用 h5netcdf 引擎): {file_path}\n")
        except Exception as e:
            print(f"错误: 无法加载文件 {file_path}: {e}")
            return

    # 打印文件信息
    print("=== 文件信息 ===")
    ds.info()

    # 打印数据集的概要
    print("\n=== 数据集概要 ===")
    print(ds)

    # 打印数据集的变量
    print("\n=== 变量详情 ===")
    for var_name, var in ds.variables.items():
        print(f"\n变量名称: {var_name}")
        print(f"  维度: {var.dims}")
        print(f"  数据类型: {var.dtype}")
        print(f"  属性: {var.attrs}")
        print(f"  数据形状: {var.shape}")

        # 尝试打印前5个数据样本（如果数据量不大）
        try:
            if 'time' in var.dims:
                sample = var.isel(time=slice(0, 5)).values
            elif 'rivid' in var.dims:
                sample = var.isel(rivid=slice(0, 5)).values
            else:
                sample = var.values[:5]
            print(f"  数据样本: {sample}")
        except Exception as e:
            print(f"  无法获取数据样本: {e}")

    # 打印数据集的坐标
    print("\n=== 坐标详情 ===")
    for coord_name, coord in ds.coords.items():
        print(f"\n坐标名称: {coord_name}")
        print(f"  维度: {coord.dims}")
        print(f"  数据类型: {coord.dtype}")
        print(f"  数据形状: {coord.shape}")
        try:
            if 'time' in coord.dims:
                sample = coord.isel(time=slice(0, 5)).values
            elif 'rivid' in coord.dims:
                sample = coord.isel(rivid=slice(0, 5)).values
            else:
                sample = coord.values[:5]
            print(f"  数据样本: {sample}")
        except Exception as e:
            print(f"  无法获取数据样本: {e}")

    # 打印数据集的属性
    print("\n=== 全局属性 ===")
    for attr_name, attr_value in ds.attrs.items():
        print(f"{attr_name}: {attr_value}")

    # 关闭数据集
    ds.close()

if __name__ == "__main__":
    # 替换为你的 NetCDF 文件路径
    nc_file_path = r"E:\ArcGIS_Project\2025.06.10_3h\output_pfaf_04_1979-2019_filtered_520.nc"
    inspect_nc_file(nc_file_path)