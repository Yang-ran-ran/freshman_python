# Matplotlib知识

## matplotlib概述

专门用于开发2D（3D）图标的包

导包

~~~python
import matplotlib.pyplot as plt
~~~

## 绘制图像基本流程

1. 创建画布-----plt.figure(figsize=(20,8),dpi=100)
   参1：画布的长宽                                        参2：像素点大小（越大越清晰）
2. 绘制图像-----plt.plot(x,y)
   参1：x轴数据，一般用列表                       参2：y轴数据，一般也是列表                      （但其实是可迭代对象）
3. 显示图像-----plt.show()

## 绘图具体流程

1. 导包，解决中文乱码
   ~~~python
   #导包
   import matplotlib.pyplot as plt
   import random
   import numpy as np
   #解决中文乱码
   plt.rcParams['font.sans-serif'] = ['SimHei']
   plt.rcParams['axes.unicode_minus'] = False
   ~~~

2. 创建画布-----plt.figure(figsize=(20,8),dpi=100)
   参1：画布的长宽                                        参2：像素点大小（越大越清晰）

   ~~~python
   #创建画布
   plt.figure(figsize=(10,5),dpi=80)
   ~~~

3. 绘制图像-----plt.plot(x,y,color='')
   参1：x轴数据，一般用列表                       参2：y轴数据，一般也是列表                      （但其实是可迭代对象）
   参3：网格线颜色设置

   ~~~python
   #准备数据（x轴,y轴）
   #x轴一小时内的分钟
   x=range(60)
   
   #y轴，天气温度值
   # y=[random.uniform(15,18) for _ in x]
   #使用numpy中的函数，但是需要注意，这个是包左不包右的
   y=np.random.uniform(15,18,60)
   
   plt.plot(x,y,color='blue')
   ~~~

4. 设置具体的x,y轴信息-----plt.xticks(原数据刻度，文字刻度)->plt.yticks(原数据刻度，文字刻度)
   ~~~python
   #设置具体的x,y轴信息
   x_ticks_label=[f'11点{i}分' for i in x]
   y_ticks=range(40)
   #参1：刻度位置（数字坐标）->用于指定x轴哪几个坐标点排放在刻度上，如果不写，默认自动根据数据均分刻度
   #参2：刻度显示文字，其长度必须与参1一样
   #参3：文字旋转45°
   #参4：旋转的方向
   plt.xticks(x[::5], x_ticks_label[::5],rotation=45,ha='right')
   plt.yticks(y_ticks[::5])
   ~~~
   
5. 设置网格-----plt.grid(linestyle='',alpha=0.3)
   ~~~python
   #设置网格
   #参1：设置网格线类型。-：表示实线；--：表示虚线
   #参2：设置网格线的深浅，默认是1，越小越浅
   plt.grid(linestyle='--',alpha=0.3)
   ~~~

6. 设置标题-----plt.title('标题',fontsize=20)
   ~~~python
   #设置标题
   plt.title('北京某天一小时内气温变化折线图',fontsize=20)
   ~~~

7. 设置x,y轴标签------plt.xlabel,plt.ylabel('标签名',fontsize=12)
   ~~~python
   plt.xlabel('时间',fontsize=12)
   plt.ylabel('温度',fontsize=12)
   ~~~

8. 设置图例------plt.legend()
   ~~~python
   #设置图例
   #注意：
   #1.需要在添加数据时，加上label，指定名才有用
   #2.	loc=	0：是自动选择位置，1-4：是根据象限（右上、左上、左下、右下）
   plt.legend(loc='best')
   plt.legend(loc=0)		#效果同上
   ~~~

9. 保存图片-----plt.savefig('路径') 
   ~~~python
   #保存图片信息，注意一定在show之前，因为show会释放figure资源
   plt.savefig(r'./my_picture.png')
   ~~~
   
10. 显示图像-----plt.show()
   ~~~python
   #具体绘图（展示）
   plt.show()
   ~~~

## 一图多坐标轴

> 绘制流程与上述基本一致，只是一些方法变化

1. 导包

   ~~~python
   import numpy as np
   import matplotlib.pyplot as plt
   import random
   #解决中文乱码
   plt.rcParams['font.sans-serif']=['Microsoft YaHei']
   plt.rcParams['axes.unicode_minus']=False
   ~~~

2. 设置画布
   ~~~python
   #设置画布
   #plt.subplots是面向对象，返回元组，我们进行拆包，得到两个对象
   fig,axes=plt.subplots(nrows=1,ncols=2,figsize=(20,8),dpi=80)
   ~~~

3. 准备数据
   ~~~python
   #准备数据
   x=range(60)
   y_bj=[np.random.uniform(12,20) for _ in x]
   y_sh=[random.uniform(10,18) for _ in x]
   ~~~

4. 将数据添加进图中
   ~~~python
   #将数据添加进坐标轴中,绘图
   axes[0].plot(x,y_bj,color='pink',linestyle='--',label='北京')
   axes[1].plot(x,y_sh,color='blue',linestyle='-',label='上海')
   ~~~

5. 设置x,y轴的刻度以及文字倾斜
   ~~~python
   #设置x,y轴的刻度
   x_ticks_label=[f'11点{i}分' for i in x]
   y_ticks=range(40)
   
   #设置左边坐标轴刻度
   axes[0].set_xticks(x[::5],x_ticks_label[::5])
   axes[0].set_yticks(y_ticks[::5])
   
   #设置右边坐标轴刻度
   axes[1].set_xticks(x[::5],x_ticks_label[::5])
   axes[1].set_yticks(y_ticks[::5])
   #设置文字斜度，防止文字过密，导致重叠
   axes[0].tick_params(axis='x',rotation=45)
   axes[1].tick_params(axis='x',rotation=45)
   ~~~

6. 设置标题，x,y轴标签
   ~~~python
   #设置标题，x,y轴标签
   #设置左边坐标轴的信息
   axes[0].set_title('北京某一小时内气温变化',fontsize=20)
   axes[0].set_xlabel('时间',fontsize=12)
   axes[0].set_ylabel('气温',fontsize=12)
   #设置右边坐标轴的信息
   axes[1].set_title('上海某一小时内气温变化',fontsize=20)
   axes[1].set_xlabel('时间',fontsize=12)
   axes[1].set_ylabel('气温',fontsize=12)
   ~~~

7. 设置网格
   ~~~python
   #设置网格
   axes[0].grid(linestyle='--',alpha=0.3)
   axes[1].grid(linestyle='-.',alpha=0.3)
   ~~~

8. 设置图例
   ~~~python
   #设置图例
   axes[0].legend(loc=0)
   axes[1].legend(loc=0)
   ~~~

9. 保存图像
   ~~~python
   #保存图像
   plt.savefig(r'./my_pic.png')
   ~~~

10. 显示图像
    ~~~python
    #将图像展示出来
    plt.show()
    ~~~

## 其它图

> 图大致包括：折线图（plot），柱状图（bar），直方图（hist），饼图（pie），散点图（scatter）
>
> - 折线图：plt.plot(x,y)                                                             **用于两列值关系**
>   #x：表示x轴值                                                                       y：表示y轴的值（即：数据值）
>
> - 柱状图：plt.bar(x,y)	                                                      **用于对比，统计**
>   #x：表示x轴的值（一般是分类）		                        y：表示y轴的值（对应分类的数量）
>
> - 直方图：plt.hist(x,bins=数字)                                              **适用于连续的数据的分布，统计**
>   #x：表示x轴的值（一般是大量数）                                    bins：表示直方的数量
> - 饼图：plt.pie(sizes,labels,autopct='%1.1f%%')                 **用于比例的统计**
>   #sizes：表示占比（和要为100）                                         labels：分类                     autopct：显示百分比
> - 散点图：plt.scatter(x_scatter,y_scatter)                             **用于散点数据统计，或两列值之间的关系**
>   #x_scatter：x轴                                                                     y_scatter：y轴值（即：数据值）
