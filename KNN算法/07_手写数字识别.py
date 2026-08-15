"""
本案例演示：KNN算法 识别图片，即：手写数字识别
介绍：
    每张图片都是由28*28 像素组成的，即：我们csv文件中每一行都有784个像素点，表示图片（每个像素）的颜色
    最终构成图像
"""
#导包
import matplotlib.pyplot as plt                             #绘图操作
import pandas as pd                                         #数据处理
from sklearn.model_selection import train_test_split        #数据预处理_数据集切分
from sklearn.neighbors import KNeighborsClassifier          #KNN算法_分类模型
import joblib                                               #保存模型
from collections import Counter                             #数据集统计去重
from sklearn.metrics import accuracy_score                  #模型评估（准确值）
import warnings                                             #忽略警告
#参1：忽略警告        参2：忽略警告的模块
warnings.filterwarnings('ignore',module='sklearn')

#定义函数，接受用户传入的索引，展示 该索引对应的图片
def show_digit(idx):
    #1.加载数据集
    df=pd.read_csv('D:\机器学习\手写数字识别.csv')
    #查看数据集
    # print(df)

    #对索引进行判断
    if idx<0 or idx>=len(df):
        print('索引越界\n')
        return

    #走到这里，说明没有越界，正常获取数据
    x=df.iloc[:,1:]         #获取特征列(拿到所有行，拿到标签列（索引为0）的所有列)
    y=df.iloc[:,0]          #获取标签列(拿到所有行，拿到标签列（索引为0）)
    #通过Counter函数来获取到每个标签值的数量
    # print(f'每个标签值的数量:{Counter(y)}')

    #查看索引所对应的值
    # print(y.iloc[idx])

    #查看x的形状
    # print(x.iloc[idx].shape)
    # print(x.iloc[idx].values)

    #将(784,)转化成(28,28)
    #这里如果直接写x.iloc[idx]则会有索引（series对象），因此加上values，获取到它的值，再进行转化
    x=x.iloc[idx].values.reshape(28,28)

    plt.imshow(x,cmap='gray')   #绘图，cmap='gray'表示灰度图
    plt.axis('off')             #关闭坐标轴
    plt.show()                  #图形展示

#定义函数，训练并保存模型
def train_model():
    #1.加载数据
    df=pd.read_csv('D:\机器学习\手写数字识别.csv')
    #获取到特征列和标签列
    x=df.iloc[:,1:]
    y=df.iloc[:,0]
    #查看x,y的形状
    print(x.shape,y.shape)
    #查看y值的分布
    print(f'y值的分布情况：{Counter(y)}')

    #2.此处可以先做特征工程之归一化（当然标准化也可以）
    #归一化：(当前值-最小值)/(最大值-最小值)-->最大值：255，最小值：0
    x=x/255

    #3.数据预处理之数据集切分
    #参1：特征列     参2：标签列      参3：测试集比例    参4：随机种子     参5：按照y值,保留原比例进行抽取
    #对于参5：因为我们知道如果随机抽取，我们可能会抽取到0~7，作为训练，后面都是预测，这是不完整的
    x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=10,stratify=y)

    #4.模型训练
    estimator=KNeighborsClassifier(n_neighbors=3)
    estimator.fit(x_train,y_train)

    #模型评估
    print(f'模型的准确率为:{estimator.score(x_test, y_test)}')
    print(f'模型的准确率为:{accuracy_score(y_test,estimator.predict(x_test))}')

    #模型保存
    #参1：需要保存的模型     参2：保存到的路径(pth,pkl)pickle文件：Python(Pandas)独有的文件类型
    # joblib.dump(estimator,r'D:\机器学习\手写数字识别模型.pth')
    # print('模型保存完成！')

#定义函数，调用模型并进行预测
#小知识点，如果使用test_model则会优先使用Python底层的包进行操作，不能调用我们自己的函数了
def use_model():
    #1.加载图片
    # 28*28像素图片(并不是真的图片，而是把28*28个像素点，以数字的形式给到x)
    x=plt.imread(r'D:\机器学习\demo.png')

    #2.绘制图片
    # plt.imshow(x,cmap='gray')
    #去掉坐标轴
    # plt.axis('off')
    #展示图片
    # plt.show()

    #3.加载模型
    estimator=joblib.load(r'D:\机器学习\手写数字识别模型.pth')

    #4.模型预测
    #4.1查看 数据集形状
    # print(x)                              #查看x中的值，我们发现得到的值已经进行归一化操作了（0~1之间）
    # print(type(x))                      #<class 'numpy.ndarray'>
    # print(x.shape)                      #(28, 28)
    # print(x.reshape(1,784).shape)       #(1, 784)
    # print(x.reshape(1,-1).shape)        #语法糖，如果不知道要转化多少列，则写成-1

    #4.2形状转化
    x=x.reshape(1,-1)

    #4.3模型预测
    #将我们图片的值给到模型，如何模型来预测，看看是不是图片中的值
    y_pre=estimator.predict(x)

    #5.打印预测结果
    print(f'模型预测结果为:{y_pre}')

if __name__ == '__main__':
    #展示对应图片
    # show_digit(10)

    #训练模型
    # train_model()

    #调用模型
    use_model()