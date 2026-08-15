"""
案例：
    利用L1 L2正则解决过拟合

欠拟合：训练集和测试集都不好
正好拟合：训练集和测试集都好
过拟合：训练集好，测试集不好
欠拟合，过拟合解释：
    欠拟合：特征较少，导致模型过于简单
    过拟合：特征较多，导致模型过于复杂
L1、L2正则化：
    都是通过alpha（正则系数、惩罚系数）来降低权重（w），alpha越大，惩罚力度越大，权重越小
L1正则：通过让权重变为0，实现特征的选择
L2正则通过让权重趋近于0，不会达到0
"""
#导包
import numpy as np                                     #准备数据
import matplotlib.pyplot as plt                        #绘图
from sklearn.linear_model import LinearRegression      #正则化模型
from sklearn.metrics import mean_squared_error         #模型评估，均方误差
from sklearn.linear_model import Lasso,Ridge           #L1正则化，L2正则化

#1.欠拟合
def dm01_under_fitting():
    #1.1加上随机种子，让数据集不变化
    np.random.seed(77)
    #1.2准备数据
    #x轴数据
    x=np.random.uniform(-3,3,size=100)      #参1：最小值     参2：最大值      参3：个数
    #y轴数据(基于线性公式来得到)-->y=0.5*x^2+x+2+噪声（噪声是为图不会重合）
    y=0.5*x**2+x+2+np.random.normal(0,1,100)        #参1；均值      参2：方差       参3：个数

    #查看x,y轴数据
    # print(f'特征:{x}')
    # print(f'标签:{y}')

    #2.数据预处理，将x轴数据转成多行一列
    X=x.reshape(-1,1)

    #3.特征工程，此处将所有的值进行训练

    #4.模型训练
    #创建正则化模型
    estimator=LinearRegression()
    #具体的训练过程
    estimator.fit(X,y)

    #5.模型预测
    y_pre=estimator.predict(X)
    # 打印出来我们可以知道，y与y_pre是完全一样的，因为属于数据泄露，但是这个主要是考察可视化拟合情况，并不考察模型的泛化能力
    # print(f'预测值:{y}')

    #6.模型评估
    print(f'均方误差：{mean_squared_error(y,y_pre)}')

    #7.绘图
    #绘制x,y的散点图（真实值）
    plt.scatter(x,y)
    #绘制x,y_pre的折线图（预测值）
    plt.plot(x,y_pre,color='red')

    #展示图形
    plt.show()
#2.正好拟合
def dm02_just_fitting():
    #1.1加上随机种子，让数据集不变化
    np.random.seed(77)
    #1.2准备数据
    #x轴数据
    x=np.random.uniform(-3,3,size=100)      #参1：最小值     参2：最大值      参3：个数
    #y轴数据(基于线性公式来得到)-->y=0.5*x^2+x+2+噪声（噪声是为图不会重合）
    y=0.5*x**2+x+2+np.random.normal(0,1,100)        #参1；均值      参2：方差       参3：个数

    #查看x,y轴数据
    # print(f'特征:{x}')
    # print(f'标签:{y}')

    #2.数据预处理，将x轴数据转成多行一列
    X=x.reshape(-1,1)

    #目前来说，由于我们的特征只有一列，导致我们的模型过于简单，导致我们出现了欠拟合，我们可以通过增加特征列的方式，来让我们的模型变得复杂
    #增加一列x^2列
    #参1：拼接左边的那一列        参2：拼接右边那一列      水平拼接
    X2=np.hstack((X,X*X))

    #3.特征工程，此处将所有的值进行训练

    #4.模型训练
    #创建正则化模型
    estimator=LinearRegression()
    #具体的训练过程
    estimator.fit(X2,y)

    #5.模型预测
    y_pre=estimator.predict(X2)
    # 打印出来我们可以知道，y与y_pre是完全一样的，因为属于数据泄露，但是这个主要是考察可视化拟合情况，并不考察模型的泛化能力
    # print(f'预测值:{y}')

    #6.模型评估
    print(f'均方误差：{mean_squared_error(y,y_pre)}')

    #7.绘图
    #绘制x,y的散点图（真实值）
    plt.scatter(x,y)
    #绘制x,y_pre的折线图（预测值）
    #sort()；从小到达给x进行排序，确保它是升序的，这样连线就不会乱连
    #argsort(x)：将x进行排序，如何将排好序的x的索引进行返回，一次取到y_pre，这样就可以完美的画出曲线图
    plt.plot(np.sort(x),y_pre[np.argsort(x)],color='red')

    #展示图形
    plt.show()
#3.过拟合
def dm03_over_fitting():
    #1.1加上随机种子，让数据集不变化
    np.random.seed(77)
    #1.2准备数据
    #x轴数据
    x=np.random.uniform(-3,3,size=100)      #参1：最小值     参2：最大值      参3：个数
    #y轴数据(基于线性公式来得到)-->y=0.5*x^2+x+2+噪声（噪声是为图不会重合）
    y=0.5*x**2+x+2+np.random.normal(0,1,100)        #参1；均值      参2：方差       参3：个数

    #查看x,y轴数据
    # print(f'特征:{x}')
    # print(f'标签:{y}')

    #2.数据预处理，将x轴数据转成多行一列
    X=x.reshape(-1,1)

    #目前来说，由于我们的特征只有一列，导致我们的模型过于简单，导致我们出现了欠拟合，我们可以通过增加特征列的方式，来让我们的模型变得复杂
    #增加多列x^2,x^3,x^4...x^10列
    #这样模型就会变得很复杂，可以模拟出过拟合
    #参1：拼接左边的那一列        参2：拼接右边那一列      水平拼接
    X3=np.hstack((X,X**2,X**3,X**4,X**5,X**6,X**7,X**8,X**9,X**10))

    #3.特征工程，此处将所有的值进行训练

    #4.模型训练
    #创建正则化模型
    estimator=LinearRegression()
    #具体的训练过程
    estimator.fit(X3,y)

    #5.模型预测
    y_pre=estimator.predict(X3)
    # 打印出来我们可以知道，y与y_pre是完全一样的，因为属于数据泄露，但是这个主要是考察可视化拟合情况，并不考察模型的泛化能力
    # print(f'预测值:{y}')

    #6.模型评估
    print(f'均方误差：{mean_squared_error(y,y_pre)}')

    #7.绘图
    #绘制x,y的散点图（真实值）
    plt.scatter(x,y)
    #绘制x,y_pre的折线图（预测值）
    #sort()；从小到达给x进行排序，确保它是升序的，这样连线就不会乱连
    #argsort(x)：将x进行排序，如何将排好序的x的索引进行返回，一次取到y_pre，这样就可以完美的画出曲线图
    plt.plot(np.sort(x),y_pre[np.argsort(x)],color='red')

    #展示图形
    plt.show()
#4.L1正则
def dm04_l1_regularization():
    #1.1加上随机种子，让数据集不变化
    np.random.seed(77)
    #1.2准备数据
    #x轴数据
    x=np.random.uniform(-3,3,size=100)      #参1：最小值     参2：最大值      参3：个数
    #y轴数据(基于线性公式来得到)-->y=0.5*x^2+x+2+噪声（噪声是为图不会重合）
    y=0.5*x**2+x+2+np.random.normal(0,1,100)        #参1；均值      参2：方差       参3：个数

    #查看x,y轴数据
    # print(f'特征:{x}')
    # print(f'标签:{y}')

    #2.数据预处理，将x轴数据转成多行一列
    X=x.reshape(-1,1)

    #目前来说，由于我们的特征只有一列，导致我们的模型过于简单，导致我们出现了欠拟合，我们可以通过增加特征列的方式，来让我们的模型变得复杂
    #增加多列x^2,x^3,x^4...x^10列
    #这样模型就会变得很复杂，可以模拟出过拟合
    #参1：拼接左边的那一列        参2：拼接右边那一列      水平拼接
    X3=np.hstack((X,X**2,X**3,X**4,X**5,X**6,X**7,X**8,X**9,X**10))

    #3.特征工程，此处将所有的值进行训练

    #4.模型训练
    #创建正则化模型
    # estimator=LinearRegression()
    #创建L1正则化对象
    estimator=Lasso(alpha=0.1)

    #具体的训练过程
    estimator.fit(X3,y)

    #5.模型预测
    y_pre=estimator.predict(X3)
    # 打印出来我们可以知道，y与y_pre是完全一样的，因为属于数据泄露，但是这个主要是考察可视化拟合情况，并不考察模型的泛化能力
    # print(f'预测值:{y}')

    #6.模型评估
    print(f'均方误差：{mean_squared_error(y,y_pre)}')

    #7.绘图
    #绘制x,y的散点图（真实值）
    plt.scatter(x,y)
    #绘制x,y_pre的折线图（预测值）
    #sort()；从小到达给x进行排序，确保它是升序的，这样连线就不会乱连
    #argsort(x)：将x进行排序，如何将排好序的x的索引进行返回，一次取到y_pre，这样就可以完美的画出曲线图
    plt.plot(np.sort(x),y_pre[np.argsort(x)],color='red')

    #展示图形
    plt.show()
#5.L2正则
def dm05_l2_regularization():
    # 1.1加上随机种子，让数据集不变化
    np.random.seed(77)
    # 1.2准备数据
    # x轴数据
    x = np.random.uniform(-3, 3, size=100)  # 参1：最小值     参2：最大值      参3：个数
    # y轴数据(基于线性公式来得到)-->y=0.5*x^2+x+2+噪声（噪声是为图不会重合）
    y = 0.5 * x ** 2 + x + 2 + np.random.normal(0, 1, 100)  # 参1；均值      参2：方差       参3：个数

    # 查看x,y轴数据
    # print(f'特征:{x}')
    # print(f'标签:{y}')

    # 2.数据预处理，将x轴数据转成多行一列
    X = x.reshape(-1, 1)

    # 目前来说，由于我们的特征只有一列，导致我们的模型过于简单，导致我们出现了欠拟合，我们可以通过增加特征列的方式，来让我们的模型变得复杂
    # 增加多列x^2,x^3,x^4...x^10列
    # 这样模型就会变得很复杂，可以模拟出过拟合
    # 参1：拼接左边的那一列        参2：拼接右边那一列      水平拼接
    X3 = np.hstack((X, X ** 2, X ** 3, X ** 4, X ** 5, X ** 6, X ** 7, X ** 8, X ** 9, X ** 10))

    # 3.特征工程，此处将所有的值进行训练

    # 4.模型训练
    # 创建正则化模型
    # estimator=LinearRegression()
    # 创建L2正则化对象
    estimator = Ridge(alpha=0.1)

    # 具体的训练过程
    estimator.fit(X3, y)

    # 5.模型预测
    y_pre = estimator.predict(X3)
    # 打印出来我们可以知道，y与y_pre是完全一样的，因为属于数据泄露，但是这个主要是考察可视化拟合情况，并不考察模型的泛化能力
    # print(f'预测值:{y}')

    # 6.模型评估
    print(f'均方误差：{mean_squared_error(y, y_pre)}')

    # 7.绘图
    # 绘制x,y的散点图（真实值）
    plt.scatter(x, y)
    # 绘制x,y_pre的折线图（预测值）
    # sort()；从小到达给x进行排序，确保它是升序的，这样连线就不会乱连
    # argsort(x)：将x进行排序，如何将排好序的x的索引进行返回，一次取到y_pre，这样就可以完美的画出曲线图
    plt.plot(np.sort(x), y_pre[np.argsort(x)], color='red')

    # 展示图形
    plt.show()
#6.测试
if __name__ == '__main__':
    #欠拟合
    # dm01_under_fitting()

    #过拟合
    # dm02_just_fitting()

    #过拟合
    # dm03_over_fitting()

    #l1正则化
    # dm04_l1_regularization()

    #l2正则化
    dm05_l2_regularization()