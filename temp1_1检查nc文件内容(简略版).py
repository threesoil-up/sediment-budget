import netCDF4 as nc

def inspect_nc_file(file_path):
    # 打开NetCDF文件
    dataset = nc.Dataset(file_path, mode='r')

    # 打印文件的基本信息
    print("NetCDF文件基本信息:")
    print(f"文件名: {file_path}")
    print(f"文件格式: {dataset.file_format}")
    print(f"文件大小: {dataset.disk_format}")
    print(f"文件标题: {dataset.title if 'title' in dataset.ncattrs() else '无标题'}")
    print(f"文件描述: {dataset.description if 'description' in dataset.ncattrs() else '无描述'}")
    print(f"文件创建时间: {dataset.history if 'history' in dataset.ncattrs() else '无历史记录'}")
    print()

    # 打印全局属性
    print("全局属性:")
    for attr_name in dataset.ncattrs():
        print(f"  {attr_name}: {getattr(dataset, attr_name)}")
    print()

    # 打印维度信息
    print("维度信息:")
    for dim_name, dim in dataset.dimensions.items():
        print(f"  {dim_name}: 大小 = {len(dim)}")
    print()

    # 打印变量信息
    print("变量信息:")
    for var_name, var in dataset.variables.items():
        print(f"  变量名: {var_name}")
        print(f"    数据类型: {var.dtype}")
        print(f"    维度: {var.dimensions}")
        print(f"    形状: {var.shape}")
        print(f"    单位: {var.units if 'units' in var.ncattrs() else '无单位'}")
        print(f"    填充值: {var._FillValue if '_FillValue' in var.ncattrs() else '无填充值'}")
        print(f"    标准名称: {var.standard_name if 'standard_name' in var.ncattrs() else '无标准名称'}")
        print()
    print()

    # 关闭文件
    dataset.close()

# 替换为你的NetCDF文件路径
file_path = r"E:\ArcGIS_Project\2025.06.10_3h\output_pfaf_04_1979-2019_filtered_520.nc"
inspect_nc_file(file_path)