"""
特征工程：
    利用专业知识的背景知识 和 技巧处理数据，用于提升 模型的性能
步骤：
    1.特征提取
    2.特征预处理（归一化，标准化）
    3.特征降维
    4.特征选择
    5.特征组合

特征预处理之 标准化介绍：
    目的：
        防止因为量纲（单位）问题，导致特征列的方差相差较大，影响模型的最终结果
        所以通过公式把 各列的值 映射到均值为0，标准差为1的 正态分布序列
    公式：
        x'=(当前值-该列的平均值)/(该列的标准差)
    应用场景：
        它一般用于处理 大数据集。
回顾：
    方差：每个值与平均值 的差值 的平方和 的平均值
    标准差：方差开根号
"""

#导包
from sklearn.preprocessing import StandardScaler

#准备数据集
x_train=[[90,2,10,40],[60,4,15,45],[75,3,13,46]]

#创建标准化模型
transfor=StandardScaler()

#进行标准化操作(得到新数据集)
new_x_train=transfor.fit_transform(x_train)

#打印进行标准化后的数据集
print(new_x_train)

#打印数据集的均值和方差（这些数据都是拟合时计算的）
print(transfor.mean_)       #平均值
print(transfor.var_)        #方差
print(transfor.scale_)      #标准差