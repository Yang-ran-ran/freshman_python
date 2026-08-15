"""
案例：
    线性回归 与 回归决策树 对比
回顾：
    CART：共两种
    1.分类决策树（常用）-->使用基尼指数 做划分
    2.回归决策树-->使用平方误差 做划分（类似于 最小二乘）
"""
#导包
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression       #线性回归_正规方程
from sklearn.tree import DecisionTreeRegressor         #回归决策树

#1.数据加载
#1.1手动准备数据集（训练集 特征、标签）
x_train=np.array([i for i in range(1,11)]).reshape(-1,1)    #将一维列表 转化为多行一列
y_train=[5.56,5.7,5.91,6.4,6.8,7.05,8.9,8.7,9,9.05]
#查看准备的数据集
print(x_train)
print(y_train)

#2.数据预处理（此处不需要）

#3.特征工程（此处也不需要）

#4.模型训练
#4.1模型创建
estimator1=LinearRegression()                          #线性回归对象
estimator2=DecisionTreeRegressor(max_depth=1)         #回归决策树_深度为1
estimator3=DecisionTreeRegressor(max_depth=3)         #回归决策树_深度为3
#4.2具体的训练过程
estimator1.fit(x_train,y_train)
estimator2.fit(x_train,y_train)
estimator3.fit(x_train,y_train)

#5.模型预测
#5.1准备测试集数据
x_test=np.arange(1,10,0.1).reshape(-1,1)
#打印测试集 特征数据
# print(x_test)
#具体的预测过程
y_pre1=estimator1.predict(x_test)
y_pre2=estimator2.predict(x_test)
y_pre3=estimator3.predict(x_test)
#打印预测结果
# print(f'线性回归预测结果:{y_pre1}')
# print(f'回归决策树_max_depth=1预测结果:{y_pre1}')
# print(f'回归决策树_max_depth3预测结果:{y_pre1}')

#6.模型评估，此处忽略

#7.绘图
#7.1创建画布
plt.figure(figsize=(10,8),dpi=100)
#7.1绘制真实值的散点图
#参1：x轴数据        参2：y轴数据     参3：散点颜色
plt.scatter(x_train,y_train,color='gray')
#7.2绘制线性回归图
plt.plot(x_test,y_pre1,color='red',label='Linear Regression')
plt.plot(x_test,y_pre2,color='blue',label='max_depth1')
plt.plot(x_test,y_pre3,color='green',label='max_depth3')
#7.3设置图例
plt.legend()
#7.4设置标题，x轴,y轴标签
plt.title('Decision Tree Regression')
plt.xlabel('data')
plt.ylabel('target')
#7.5展示图像
plt.show()
