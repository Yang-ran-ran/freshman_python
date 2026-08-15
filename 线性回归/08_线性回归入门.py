"""
本案例演示：
    线性回归API操作：
概念：
    线性回归：用回归方程（函数）对一个（多个）自变量（特征）和一个因变量（标签）之间的关系进行建模
分类：
    一元线性回归：y=kx+b(k：斜率，b：截距)-->在机器学习中为：y=wx+b(w:权重，b：偏置)
    多元线性回归：y=w1x1+w2x2+w3x3+...+wnxn+b
误差：预测值-真实值
损失函数(Loss Function)：
    用于描述 每个样本点 和 其预测值之间关系的，让损失函数最小，就是让误差和小，线性回归效率，评估越高
问题：如何让损失函数最小？
答案：
    思路1：正规方程。
    思路2：梯度下降法
损失函数的分类：
    最小二乘：每个样本点误差的平方和
    均方误差(MSE)：每个样本点误差的平方和/样本个数(Mean Square Error)
    平均绝对误差(MAE)：每个样本点误差的绝对值/样本个数(Mean Absolute Error)
"""
#1.导包
from sklearn.linear_model import LinearRegression

#2.加载数据（准备数据）
x_train=[[160],[166],[172],[174],[180]]
y_train=[56.3,60.6,65.1,68.5,75]
x_test=[[176]]

#3.数据预处理（切分数据集，但是这里手动传值，不需要进行切分了）
#4.特征工程（归一化、标准化，但是这里只有一列，因此不会出现量纲问题）

#5.模型训练
#创建模型对象
estimator=LinearRegression()

#具体的训练过程（拟合）
estimator.fit(x_train,y_train)
#查看权重与偏置
print(f'权重：{estimator.coef_}')
print(f'偏置：{estimator.intercept_}')

#模型预测
y_pre=estimator.predict(x_test)
#打印预测值
print(y_pre)