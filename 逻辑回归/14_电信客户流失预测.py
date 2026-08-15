"""
案例：使用逻辑回归来预测电信客户的流失
"""

#导包
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
#准确率、精确率、召回率、f1值、ROC曲线与AUC指标值、分类评估报告
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,roc_auc_score,classification_report

#1.定义函数，数据预处理
def dm01_data_preprocess():
    #1.1从CSV文件中，读取数据
    churn_df=pd.read_csv(r'D:\机器学习\churn.csv')
    #查看数据集基本信息
    # churn_df.info()
    #查看前5行数据
    # print(churn_df.head())

    #1.2对Churn,gender进行热编码处理
    #因为Churn和gender列都是object（字符串）类型，方便后续操作
    #核心目的是让原本无法被算法直接处理的分类特征，能够适配机器学习模型
    churn_df=pd.get_dummies(churn_df,columns=['Churn','gender'])
    #查看热编码处理后的数据基本信息与前5条数据
    # churn_df.info()
    # print(churn_df.head())

    #1.3处理热编码后的冗余列
    churn_df.drop(['Churn_No','gender_Male'],inplace=True,axis=1)       #底层默认删行，axis=1表示删列
    # churn_df.info()
    # print(churn_df.head())

    #1.4修改列名：Churn_Yes-->flag：表示客户流失
    churn_df.rename(columns={'Churn_Yes':'flag'},inplace=True)
    churn_df.info()
    print(churn_df.head())

    #1.5查看标签的分类均衡情况
    print(churn_df.flag.value_counts())
    #由查看得知，分布并不均衡

#2.定义函数，数据可视化
def dm02_data_visualization():
    #将dm01的步骤走一遍，熟悉一下，实际开发可直接使用dm01
    #2.1从CSV文件中，读取数据集
    churn_df=pd.read_csv(r'D:\机器学习\churn.csv')

    #2.2对churn,gender两列，进行热编码(one-hot)操作
    churn_df=pd.get_dummies(churn_df,columns=['Churn','gender'])

    #2.3处理热编码后冗余的列
    churn_df.drop(columns=['Churn_No','gender_Male'],axis=1,inplace=True)       #默认删行(0),手动改为列(1)

    #2.4将Churn_Yes改名为flag
    churn_df.rename(columns={'Churn_Yes':'flag'},inplace=True)

    #2.5查看标签的分布情况（在这里没什么用，这是单纯看看）
    # print(churn_df.flag.value_counts())

    #2.6数据可视化
    #需求：基于月度会员，查看客户流失情况
    #2.6.1查看列名
    #列名为：'Partner_att', 'Dependents_att', 'landline', 'internet_att', 'internet_other', 'StreamingTV',
    #'StreamingMovies', 'Contract_Month','Contract_1YR', 'PaymentBank', 'PaymentCreditcard', 'PaymentElectronic',
    # 'MonthlyCharges', 'TotalCharges', 'flag', 'gender_Female'],
    # print(churn_df.columns)

    #2.7具体的绘制过程
    #参1：数据集     参2：x轴       参3：分类字段
    sns.countplot(data=churn_df,x='Contract_Month',hue='flag')

    #2.8展示图像
    plt.show()

#3.定义函数，模型的训练、预测、评估
def dm03_logistic_regression():
    #1.加载数据
    churn_df=pd.read_csv(r'D:\机器学习\churn.csv')

    #2.数据预处理
    #2.1对Churn、gender两列进行one-hot编码,让原本无法被模型直接处理的分类特征，适配机器学习模型
    churn_df=pd.get_dummies(churn_df,columns=['Churn','gender'])
    #2.2处理one-hot编码后，出现的冗余列
    churn_df.drop(columns=['Churn_No','gender_Male'],axis=1,inplace=True)
    #2.3修改Churn_Yes-->flag
    churn_df.rename(columns={'Churn_Yes':'flag'},inplace=True)
    #2.4抽取特征
    #x为特征，分别为：月度会员，是否有电信互联网服务，是否电子支付
    #y为标签，分别为：流失、不流失
    x=churn_df[['Contract_Month','internet_att','PaymentElectronic']]
    y=churn_df.flag
    #2.5切分数据集
    x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=77)

    #3.特征工程（特征提取，特征预处理_归一化、标准化，特征降维，特征选择，特征组合）
    # print(churn_df.Contract_Month)
    # print(churn_df.internet_att)
    # print(churn_df.PaymentElectronic)
    #我们查看所抽取的三列特征，发现均是0，1数据，则我们在此处不需要进行标准化操作

    #4.模型训练
    estimator=LogisticRegression()
    estimator.fit(x_train,y_train)

    #5.模型预测
    y_pre=estimator.predict(x_test)
    #5.2打印预测值
    print(y_pre)

    #6.模型评估
    #准确率
    print(f'模型的准确率:{estimator.score(x_test,y_test)}')       #预测前
    print(f'模型的准确率:{accuracy_score(y_test,y_pre)}')       #预测后
    print(f'模型的精确率:{precision_score(y_test,y_pre)}')
    print(f'模型的召回率:{recall_score(y_test,y_pre)}')
    print(f'模型的f1值:{f1_score(y_test,y_pre)}')
    print(f'模型的ROC曲线与AUC指标值:{roc_auc_score(y_test,y_pre)}')

    print('-'*23)
    #macro avg：宏平均，即：不考虑样本权重问题，直接求平均，适用于：数据均衡的情况
    #weighted avg：权重平均，即：考虑样本权重，求平均，适用于：数据不均衡的情况
    print(f'模型的分类评估报告\n{classification_report(y_test,y_pre)}')
#4.测试
if __name__ == '__main__':
    #数据预处理
    # dm01_data_preprocess()

    #数据可视化
    # dm02_data_visualization()

    #模型训练、预测、评估
    dm03_logistic_regression()