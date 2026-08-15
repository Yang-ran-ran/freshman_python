"""
案例：
    逻辑回归预测癌症病例
回顾：
    概述：
        逻辑回归属于有监督学习，有特征、有标签，且标签离散（不连续）
    原理
        把（线性回归的预测）值，通过Sigmoid激活函数，映射到区间（0，1）之间（y轴），结合阈值进行分类（一般为二分类，正负样本）
        （规定：数量少的为正样本）
    损失函数：
        极大似然估计 的负数形式
机器学习建模流程回顾：
    1.数据加载
    2.数据预处理_异常值处理_切分数据集
    3.特征工程（特征提取、特征预处理_标准化、特征降维、特征选择、特征组合）
    4.模型训练
    5.模型预测
    6.模型评估
"""
#导包
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split        #数据集切分
from sklearn.preprocessing import StandardScaler            #标准化
from sklearn.linear_model import LogisticRegression         #逻辑回归
from sklearn.metrics import accuracy_score                  #模型评估

#1.数据加载
data=pd.read_csv(r'D:\机器学习\breast-cancer-wisconsin.csv')
#查看基本信息
#我们发现无空值，因为使用'?'来填充的，我们待会需要将'?'转化为np.nan，再进行缺失值的处理
# print(data.info())

#2.数据预处理_缺失值处理
#2.1将'?'转化为np.nan
#参1：需要替换的值      参2：替换后的值        参3：是否直接修改原数据
data.replace('?',np.nan,inplace=True)

#2.2缺失值处理_这里我们直接删除（因为缺失值只有16条）
#直接在原数据上进行修改
data.dropna(inplace=True)

#2.3查看处理后的基本信息
#我们发现数据减少了，缺失值删除成功。
#但是我们又会有新的问题，删除缺失值后，索引是不连续了，所以在需要的时候我们可以通过reset_index(inplace=True)来将索引重置，这里我们并不需要
# data.info()

#3.特征工程
#3.1特征提取-->提取出特征和标签
#因为特征是从第一列开始，到倒数第二列，iloc[]是包左不包右
x=data.iloc[:,1:-1]             #提取特征
y=data.iloc[:,-1]               #提取标签
# y=data['Class']               #效果同上
# y=data.Class                  #效果同上

#查看特征与标签
print(x[:5])        #x.head()   效果相同
print(y[:5])        #y.head()   效果相同（Series也可以使用head()函数）

#3.2切分数据集（由于我们现在才提取到了特征与标签，所以现在才进行切分数据集）
#同时我们需要知道，切分数据集是需要在标准化之前的，否则会发现数据泄露
#参1：特征      参2：标签       参3：测试集比例        参4：随机种子：确保每次运行的数据是相同的
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=77)

#3.3标准化
#创建标准化对象
transfer=StandardScaler()
x_train=transfer.fit_transform(x_train)     #训练+标准化（只有第一步才需要进行训练）
x_test=transfer.transform(x_test)           #标准化

#4.模型训练
#4.1创建逻辑回归的对象
estimator=LogisticRegression()

#4.2具体的训练过程
estimator.fit(x_train,y_train)

#5.模型预测
#5.1具体的预测过程
y_pre=estimator.predict(x_test)

#5.2打印预测值
print(f'预测值为：{y_pre}')

#6.模型评估
print(f'预测前的正确率（准确率）：{estimator.score(x_test,y_test)}')         #参1：测试集特征       #参2：测试集标签
print(f'预测后的正确率（准确率）：{accuracy_score(y_test,y_pre)}')           #参1：测试集标签（真实值）       #参2：预测值

#由此案例，我么引出了一个问题，那就是逻辑回归我们如果使用准确率来进行评估，并不是很好
#虽然可以用，但是结果步精准，因为逻辑回归模型主要用于：二分类。即：A类、B类
#所以要通过 混淆矩阵来评估，即：精确率，召回率，F1值（F1-Score），ROC曲线，AUC值