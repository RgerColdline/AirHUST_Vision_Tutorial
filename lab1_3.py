import cv2
import numpy as np
import matplotlib.pyplot as plt

# # 读取图像
image = cv2.imread('./data/processed_lena.jpg')
#
# # 检查图像基本信息
# print(f"图像形状: {image.shape}")  # (高度, 宽度, 通道数)
# print(f"数据类型: {image.dtype}")  # 通常是 uint8
#
# # 使用matplotlib显示图像（注意OpenCV的BGR与matplotlib的RGB差异）
# plt.figure(figsize=(12, 6))
# plt.subplot(1, 2, 1)
# plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
# plt.title('疑似通道错乱的图像')
# plt.axis('off')
# plt.show()
# 假设我们已经确定异常区域是R和B通道互换
# 创建图像的副本以避免修改原图
corrected_image = image.copy()

# 假设我们已经获得了异常区域的坐标（例如通过矩形框或掩码定义）
# 这里用 [y_start:y_end, x_start:x_end] 表示异常区域

y_start,y_end,x_start,x_end=302,800,50,202

abnormal_region = corrected_image[y_start:y_end, x_start:x_end]

# 针对不同的调换方式，重新排列通道顺序
# 例如，如果判断是BGR变成了RGB，则进行如下转换
# 方法1：使用索引直接交换通道
abnormal_region_fixed = abnormal_region[:, :, [2, 1, 0]]  # BGR -> RGB

# 或者，如果判断是BGR变成了BRG（即G和R交换）
# abnormal_region_fixed = abnormal_region[:, :, [0, 2, 1]]  # BGR -> BRG

# 将修复后的区域放回图像中
corrected_image[y_start:y_end, x_start:x_end] = abnormal_region_fixed

y_start,y_end,x_start,x_end=50,300,100,550
abnormal_region = corrected_image[y_start:y_end, x_start:x_end]
abnormal_region_fixed = abnormal_region[:, :, [0, 2, 1]]
corrected_image[y_start:y_end, x_start:x_end] = abnormal_region_fixed

# 并排显示修复前后的图像进行对比
plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title('修复前')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.imshow(cv2.cvtColor(corrected_image, cv2.COLOR_BGR2RGB))
plt.title('修复后')
plt.axis('off')
plt.tight_layout()
plt.show()

# 计算修复区域的平均颜色变化等指标进行量化验证
original_mean_color = np.mean(image[y_start:y_end, x_start:x_end], axis=(0,1))
fixed_mean_color = np.mean(corrected_image[y_start:y_end, x_start:x_end], axis=(0,1))
print("原始异常区域平均颜色 (BGR):", original_mean_color)
print("修复后区域平均颜色 (BGR):", fixed_mean_color)

# 保存修复后的图像
cv2.imwrite('fixed_lena.jpg', corrected_image)
print("修复后的图像已保存为 'fixed_lena.jpg'")