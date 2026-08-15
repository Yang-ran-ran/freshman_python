"""
本案例主要演示：通过KNN算法对鸢尾花的数据进行分类
    回顾：机器学习项目的研发流程
        1.数据加载-->将数据拿到
        2.数据预处理-->数据集的切分
        3.特征工程（特征提取、特征预处理-->标准化、特征降维、特征选择、特征组合）
        4.模型训练-->KNN算法（拟合）
        5.模型评估-->
        6.模型预测
"""
#1.导包
from sklearn.datasets import load_iris                  #加载鸢尾花测试集
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split    #分隔训练集和测试集
from sklearn.preprocessing import StandardScaler        #数据标准化
from sklearn.neighbors import KNeighborsClassifier      #KNN算法 分类对象
from sklearn.metrics import accuracy_score              #模型评估的，计算模型预测的准确率

#2.加载数据集
def dm01_load_iris():
    # 2.1加载数据
    iris_data = load_iris()
    #2.2查看数据集
    # print(iris_data)            #字典类型
    # print(type(iris_data))      #<class 'sklearn.utils._bunch.Bunch'>
    #查看所有的键
    # print(iris_data.keys())
    #查看所有的值
    # print(iris_data.values())
    #查看前5条特征
    print(f'前5条特征：{iris_data.data[:5]}')
    #查看前5条标签
    print(f'前5条标签：{iris_data.target[:5]}')
    #查看框架
    print(f'数据集框架：{iris_data.frame}')
    #查看特征名(sepal:花萼     petal:花瓣)
    print(f'数据集特征名：{iris_data.feature_names}')  #['sepal length', 'sepal width', 'petal length', 'petal width']
    #查看标签名
    print(f'数据集标签名：{iris_data.target_names}')   #['setosa' 'versicolor' 'virginica']
    #查看数据集文件名
    print(f'数据集文件名：{iris_data.filename}')
    #查看数据集所在模型
    print(f'数据集模型：{iris_data.data_module}')
    #查看数据集描述
    print(f'数据集描述：{iris_data.DESCR}')

#3.数据集可视化
def dm02_show_iris():
    #加载数据集
    iris_data=load_iris()
    #将数据集封装成DataFrame对象,将特征值传入,并设置列名
    iris_df=pd.DataFrame(iris_data.data,columns=iris_data.feature_names)
    #将标签列添加进去
    iris_df['label']=iris_data.target
    #可视化(不需要创建画图，与regplot()函数的区别是：直观函数可以有分组字段，但是regplot没有)
    sns.lmplot(iris_df,x='sepal length (cm)',y='sepal width (cm)',hue='label',fit_reg=True)
    #设置标题
    plt.title('iris dataset')
    #展示图像
    plt.show()

#4.数据集切分（实际工作中，一般按8：2或7：3进行切分）
def dm03_split_train():
    #加载数据
    iris_data=load_iris()

    #数据集进行切分
    #参1：特征值     参2：标签值      参3：test_size：测试集比例（总和为1，当然，此处也可以写train_size）
    #参4：随机种子（如果不指定，则每次切分数据都是不同的，只要指定数据就不会变化）
    #返回值：x_train,x_test,y_train,y_test(因为它是按data切分，再切分target的)
    x_train,x_test,y_train,y_test=train_test_split(iris_data.data,iris_data.target,test_size=0.2,random_state=77)
    print(f'训练集特征：{x_train},个数{len(x_train)}')
    print(f'测试集特征：{x_test},个数{len(x_test)}')
    print(f'训练集标签：{y_train},个数{len(y_train)}')
    print(f'测试集特征：{y_test},个数{len(y_test)}')

#5.定义函数，实现鸢尾花完整案例（加载数据、数据预处理、特征工程、模型训练、模型预测、模型评估）
def dm04_iris_evaluate_test():
    #数据加载
    iris_data=load_iris()

    #数据预处理(将数据集按照8：2的比例，切分成训练集和测试集)
    x_train,x_test,y_train,y_test=train_test_split(iris_data.data,iris_data.target,test_size=0.2,random_state=77)

    #特征工程
    #1.特征提取（由于我们的特征就4个，并且都是我们需要使用的，因此这步忽略）
    #2.特征预处理，由于我们看到这个数据大多集中在0~10之间，其实可以不做标准化，但为了步骤完整，我们可以加上标准化
    #创建标准化对象
    transfor=StandardScaler()
    #对特征列进行标准化，即：x_train,x_test
    #fit_transfrom与transform的区别在于：fit_transform:训练、转化（适用于第一次标准化时使用）   transform:转化
    x_train=transfor.fit_transform(x_train)
    x_test=transfor.transform(x_test)

    #模型训练
    #创建模型对象（这里我们使用K近邻（KNN）模型）
    estimator=KNeighborsClassifier(n_neighbors=3)
    #具体的训练模型动作（拟合）
    estimator.fit(x_train,y_train)      #传入训练集特征、训练集标签

    #模型预测
    #场景1：对刚才切分的数据集进行预测（30条）
    y_pre=estimator.predict(x_test)
    print(f'预测值为:{y_pre}')              #得到每种花的类型（0，1，2）
    #场景2：对新数据集（150条以外）进行预测
    #自己写数据集
    my_data=[[7.8,2.1,3.9,1.6]]
    #由于上面我们对数据集进行标准化，因此，对于引入的新数据集，我们也需要进行标准化
    my_data=transfor.transform(my_data)
    #进行预测
    new_y_pre=estimator.predict(my_data)
    print(f'预测值为:{new_y_pre}')          #得到每种花的类型（0，1，2）

    #查看上述数据集每种分类的概率
    y_pre_proba=estimator.predict_proba(my_data)
    print(f'(各种分类)预测的概率：{y_pre_proba}')

    #模型评估
    #1.直接评分，基于训练集的特征 和 训练集的标签(分类算法的score底层调用的就是accuracy_score)
    print(f'模型评分(正确率、准确率)为:{estimator.score(x_train,y_train)}')

    #2.基于测试集的标签 和 预测结果
    print(f'模型评分(正确率、准确率)为:{accuracy_score(y_test,y_pre)}')


if __name__ == '__main__':
    #加载数据集并查看数据
    # dm01_load_iris()

    #数据集可视化
    # dm02_show_iris()

    #数据切分
    # dm03_split_train()

    #鸢尾花案例完整实现
    dm04_iris_evaluate_test()