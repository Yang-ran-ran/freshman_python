"""
案例：
    本案例主要演示搭建混淆矩阵来评估逻辑回归
回顾：
    逻辑回归：
        属于机器学习中的有监督学习，有特征、有标签，标签离散
        我们如果使用准确率（预测正确的样本/总样本），这样无法对个体进行决策，效果不好
        因此我们引入混淆矩阵，以此来求得精确率、召回率、F1-Score值，用来对逻辑回归做评估
    混淆矩阵：
        用来描述 真实值 和 预测值 之间的关系
    图解：
                         正例（预测）           反例（预测）
        正例（真实）      真正例（TP）           伪反例（FN）
        反例（真实）      伪正例（FP）           真反例（TN）
    结论：
        1.我们一般关注谁，想要识别谁，就把谁当作正例（一般是数量少的）
        2.精确率：Precision=TP/(TP+FP)
        3.召回率：Recall=TP/(TP+FN)
        4.F1值：F1=2*((Precision*Recall)/(Precision+Recall))
"""

#导包
import pandas as pd
from sklearn.metrics import confusion_matrix,precision_score,recall_score,f1_score        #混淆矩阵,精确率、召回率、F1-Score值（F1值）

#需求：已知：样本集 10个样本，有6个恶性肿瘤，4个良性肿瘤样本，我们假设恶行肿瘤为正
#模型A预测对了3个恶行肿瘤样本，4个良性肿瘤样本
#模型B预测对了6个恶性肿瘤样本，1个良性肿瘤样本
#搭建混淆矩阵，并分别求模型A、B的精确率、召回率、F1-Score值（F1值）

#1.准备数据
y_train=['恶性','恶性','恶性','恶性','恶性','恶性','良性','良性','良性','良性']
#A模型的预测结果
y_pre_A=['恶性','恶性','恶性','良性','良性','良性','良性','良性','良性','良性']
#B模型预测结果
y_pre_B=['恶性','恶性','恶性','恶性','恶性','恶性','恶性','恶性','恶性','良性']

#2.分类搭建模型A、B的 搭建混淆矩阵
#2.1confusion_matrix中有一个参数是labels,
#用来指定正反例的顺序，我们在此手动指定.需要注意的是，这里面的标签，一定是数据集中的.同时让在第一个位置的，就是我们需要关注的（一般是正例）
labels=['恶性','良性']

#2.2搭建模型A的混淆矩阵
#参1：真实值     参2：预测值      参3：标签顺序
cm_A=confusion_matrix(y_train, y_pre_A,labels=labels)

#2.3搭建模型B的混淆矩阵
cm_B=confusion_matrix(y_train, y_pre_B,labels=labels)

#3.分别打印模型A、B的混淆矩阵
#3.1为了让打印结果更好看，我们将矩阵转化为DataFrame对象
#同时我们修改行号与列号
df_label=['恶性（正例）','良性（反例）']
df_A=pd.DataFrame(cm_A,index=df_label,columns=df_label)
df_B=pd.DataFrame(cm_B,index=df_label,columns=df_label)
#3.2模型A的混淆矩阵
print(f'模型A混淆矩阵：\n{df_A}')

#3.3模型B的混淆矩阵
print(f'模型B混淆矩阵：\n{df_B}')

#4.计算精确率、召回率、F1-Score（F1值）
#4.1模型A的精确率、召回率、F1-Score（F1值）
#参1：真实值     参2：预测值      参3：指定谁是正例
print(f'模型A的精确率：{precision_score(y_train,y_pre_A,pos_label='恶性')}')
print(f'模型A的召回率：{recall_score(y_train,y_pre_A,pos_label='恶性')}')
print(f'模型A的F1_score值：{f1_score(y_train,y_pre_A,pos_label='恶性')}')

#4.2：模型B的精确率、召回率、F1-Score（F1值）
print(f'模型B的精确率：{precision_score(y_train,y_pre_B,pos_label='恶性')}')
print(f'模型B的召回率：{recall_score(y_train,y_pre_B,pos_label='恶性')}')
print(f'模型B的F1_score值：{f1_score(y_train,y_pre_B,pos_label='恶性')}')