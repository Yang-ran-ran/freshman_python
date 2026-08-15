"""
案例：随机梯度下降预测boston房价

线性回归：
    利用回归方程（函数）来描述（一个或多个）自变量（特征）和因变量（标签之间的）之间的关系
    线性回归算法 属于 有监督学习之  有特征，有标签，且标签连续的
线性回归的分类：
    一元线性回归：1个特征列，1个标签列（y=w*x+b）
    多元线性回归：多个特征列，1个标签列（y=w1*x1+w2*x2+w3*x3+...+b=w的转置*x+b）
如何衡量回归模型的好坏？
    思路：
        预测值与真实值之间的误差，误差越小，模型越好-->损失函数
    具体方案：
        1.最小二乘：         每个(样本)误差平方和
        2.均方误差：         每个(样本)误差平方和/样本总数
        3.均方根误差：       每个(样本)误差平方和/样本总数 的 平方根
        4.平均绝对误差：     每个(样本)误差的绝对值之和/样本总数
如何让损失函数最小？
    思路1：梯度下降：   全梯度下降（full gridient descent FGD）,随机梯度下降(SGD),
    小批量梯度下降(推荐 mini-batch),随机平均梯度下降(SAG)
    思路2：正规方程
"""

#导包
# from sklearn.datasets import load_boston        #加载数据集（但是这个数据集没有用了）
from sklearn.model_selection import train_test_split    #数据预处理_数据集切分
from sklearn.preprocessing import StandardScaler        #特征工程_标准化
# from sklearn.linear_model import LinearRegression       #模型训练_正规方程
from sklearn.linear_model import SGDRegressor             #模型训练_随机梯度下降
from sklearn.metrics import mean_squared_error,mean_absolute_error,root_mean_squared_error  #模型评估
from sklearn.linear_model import Ridge,RidgeCV          #L2范数
import pandas as pd
import numpy as np
#1.加载数据
# boston_data=load_boston()

data_url = "http://lib.stat.cmu.edu/datasets/boston"
raw_df = pd.read_csv(data_url, sep="\\s+", skiprows=22, header=None)
data = np.hstack([raw_df.values[::2, :], raw_df.values[1::2, :2]])      #hstack水平拼接
target = raw_df.values[1::2, 2]

#查看数据集
# print(data.shape)
# print(data[:5])
# print(target[:5])

#2.数据预处理_切分数据集
x_train, x_test, y_train, y_test = train_test_split(data, target, test_size=0.2, random_state=77)

#3.特征工程_标准化
#创建标准化对象
transfer=StandardScaler()
#具体的标准化过程(标准化后，需要将标准化后的值给到x_train,x_test)
x_train=transfer.fit_transform(x_train)
x_test=transfer.transform(x_test)

#4.模型训练
#创建随机梯度下降模型
#参1：是否加入偏置      参2：学习率是否变化（这里恒定不变）      参3：学习率
estimator=SGDRegressor(fit_intercept=True,learning_rate='constant',eta0=0.01)
#具体的训练过程
estimator.fit(x_train, y_train)
#查看权重和偏置
print(f'权重：{estimator.coef_}')
print(f'偏置：{estimator.intercept_}')

#5.模型预测
y_pre=estimator.predict(x_test)
#打印预测结果
print(f'预测值为:{y_pre}')

#6.模型评估
print(f'均方误差:{mean_squared_error(y_test, y_pre)}')
print(f'均方根误差:{root_mean_squared_error(y_test, y_pre)}')
print(f'平均绝对误差:{mean_absolute_error(y_test, y_pre)}')