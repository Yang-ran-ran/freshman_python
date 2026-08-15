"""
本案例演示：
    交叉验证 和 网格搜索
交叉验证：
    原理：
        把数据（训练集）分成n份，例如分成4份
        第1次：把第1份数据作为验证集（测试集），其它作为训练集，训练模型，模型预测，获取：准确率->准确率1
        第2次：把第2份数据作为验证集（测试集），其它作为训练集，训练模型，模型预测，获取：准确率->准确率2
        第3次：把第3份数据作为验证集（测试集），其它作为训练集，训练模型，模型预测，获取：准确率->准确率3
        第4次：把第4份数据作为验证集（测试集），其它作为训练集，训练模型，模型预测，获取：准确率->准确率4
        然后计算上述的4次准确值的 平均值，作为：模型最终的准确率

        假设第4次最好（准确率最高），则：用全部数据（训练集+测试集）训练模型，再次用（第4次的）测试集对模型测试
    目的：
        为了让模型的最终验证结果更准确

网格搜索：
    目的/作用：
        接受超参可能出现的值，然后对于 超参的每个值进行 交叉验证，获取到 最优超参组合
    超参数：
        需要用户手动录入的数据，不同的超参（组合），可能会影响模型的最终评测结果

大白话解释：
    网格搜索 + 交叉验证，本质上指的是GridSearchCV这个API，它会帮我们找到最优超参（供参考）
"""

#导包
from sklearn.datasets import load_iris                                   #加载数据
from sklearn.model_selection import train_test_split,GridSearchCV        #模型预处理_数据集切分
from sklearn.preprocessing import StandardScaler                         #特征工程_标准化
from sklearn.neighbors import KNeighborsClassifier                       #模型训练_分类模型
from sklearn.metrics import accuracy_score                               #模型预测_准确值

#加载数据
iris_data=load_iris()

#模型预处理之数据集切分
#参1：数据集特征       参2：数据集标签        参3：测试集比例        参4：随机种子
x_train,x_test,y_train,y_test=train_test_split(iris_data.data,iris_data.target,test_size=0.2,random_state=22)

#特征工程之标准化
#创建标准化对象
transfer=StandardScaler()
#将训练集特征进行标准化
x_train=transfer.fit_transform(x_train)
#将测试集特征进行标准化
x_test=transfer.transform(x_test)

#模型训练
#创建KNN的分类模型对象
estimator=KNeighborsClassifier()
#定义字典，记录可能超参出现的值
param_dict={'n_neighbors':[i for i in range(1,11)]}
#创建GridSearchCV对象，寻找最优超参，使用交叉验证 和 网格搜索
#参1：需要进行寻找超参的模型对象
#参2：超参可以出现的值
#参3：交叉验证的折数（这个地方是4折，这里总共需要4*10次验证）
estimator=GridSearchCV(estimator=estimator,param_grid=param_dict,cv=4)

#具体的模型训练
estimator.fit(x_train,y_train)
#打印最优超参组合
print(f'最优评分{estimator.best_score_}')
print(f'最优超参组合{estimator.best_params_}')
print(f'最优估计器对象{estimator.best_estimator_}')
print(f'具体交叉验证结果{estimator.cv_results_}')


#模型评估
#创建KNN分类模型对象
#estimator=estimator.best_estimator_
estimator=KNeighborsClassifier(5)

#模型训练
estimator.fit(x_train,y_train)

#模型预测
y_pre=estimator.predict(x_test)

#模型评估
#参1：真实值     参2：预测值
print(f'模型的准确率:{accuracy_score(y_test,y_pre)}')
print(f'模型的准确率:{estimator.score(x_train,y_train)}')



