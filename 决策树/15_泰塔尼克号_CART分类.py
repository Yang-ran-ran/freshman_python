"""
案例：
    使用决策树中的 CART树对泰塔尼克号 生存状态 进行 分类
"""

#导包
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import plot_tree                          #绘图
from sklearn.model_selection import train_test_split        #切分数据集
from sklearn.tree import DecisionTreeClassifier             #模型训练
from sklearn.metrics import classification_report           #模型评估_分类评估报告

# 1.加载数据
data_df=pd.read_csv(r'D:\机器学习\train.csv')
# 1.2查看基本信息
# data_df.info()
# 1.3查看前5条数据
# print(data_df.head())

# 2.数据预处理
# 2.1提取需要的特征与标签
x=data_df[['Pclass','Sex','Age']]
y=data_df['Survived']
# 2.2查看提取出来的特征与标签 以及 基本信息
# x.info()
# print(x.head())
# print(y.head())
#再查看基本信息之后，我们发现了两个问题     1.Age列的数据缺失了，并且缺失量较大，因此我们使用填充      2.Sex列的类型是Object，需转化为bool
# 2.3将Age列的缺失值用Age的平均值进行填充
# x['Age'].fillna(x.Age.mean(),inplace=True)            # 会报警告
x=x.copy()                                              # 复制一份数据，再进行覆盖，处理报警告问题
x['Age']=x['Age'].fillna(x.Age.mean())                  # 依旧会报警告，但是这里我们只需要再前面加上一个x=x.copy即可
#查看处理后的基本信息
# x.info()
# 2.4将Sex列的类型转化为bool，采用one-hot编码
# 参1：需要处理的数据集       参2：需要处理的列
x=pd.get_dummies(data=x,columns=['Sex'])
#查看处理后的基本信息
# x.info()
# 2.5处理one-hot编码后的冗余列(Sex_male)
x.drop(columns=['Sex_male'],axis=1,inplace=True)
# 查看处理后的基本信息
x.info()
# 2.6切分数据集
x_train, x_test, y_train, y_test = train_test_split(x,y,test_size=0.2,random_state=77)

# 3.特征工程（特征提取、特征预处理、特征降维、特征选择、特征组合）
#此处由于量纲相差不大，因此我们不进行标准化操作

# 4.模型训练
# 4.1创建模型对象
estimator=DecisionTreeClassifier(max_depth=10)
# 4.2具体的训练过程
estimator.fit(x_train,y_train)

# 5.模型预测
y_pre=estimator.predict(x_test)
# 5.1打印预测结果
print(y_pre)

# 6.模型评估
# 参1：真实值        参2：预测值
print(f'模型的分类评估报告:\n{classification_report(y_test,y_pre)}')

# 7.可视化 CARt决策树 图
# 7.2创建画布
# 参1：画布大小       参2：像素值（默认为100）
plt.figure(figsize=(30,20),dpi=100)
# 7.3具体的绘制过程
plot_tree(estimator,filled=True,max_depth=10)
#7.4展示图像
plt.show()


