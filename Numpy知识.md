# Numpy学习

## numpy概述

> numpy主要用于多维数组执行计算，广泛用于：
>
> - 机器学习模型
> - 图像处理和计算机图形学
> - 数学任务

## numpy基础知识

1. ndarray对象：

   > ndarray是Numpy中一种基本数据对象，它是一系列**同类型**数据的集合。
   > ndarray有多个属性：

   - T：转置

   - size：数组中元素个数

   - dtype：数组元素的数据类型对象

   - ndim：数组的维度

   - shape：数组的形状

   - data：指向存放数组数据的python buffer对象
     ~~~python
     #1.创建numpy的 ndarray对象
     arr1=np.arange(15).reshape(3,5)
     print(arr1)
     #演示numpy的基本属性
     print(f'numpy的轴：{arr1.ndim}')
     print(f'numpy的维度：{arr1.shape}')
     print(f'numpy的元素类型：{arr1.dtype}')
     print(f'numpy的元素个数：{arr1.size}')
     print(f'numpy的元素占用字节数：{arr1.itemsize}')
     print(f'numpy的类型：{type(arr1)}')
     
     """
     [[ 0  1  2  3  4]
      [ 5  6  7  8  9]
      [10 11 12 13 14]]
     numpy的轴：2
     numpy的维度：(3, 5)
     numpy的元素类型：int64
     numpy的元素个数：15
     numpy的元素占用字节数：8
     numpy的类型：<class 'numpy.ndarray'>
     """
     ~~~

     > 注意numpy中的axis=0是压缩行，按列求值
     > axis=1，压缩列，按行求值

2. 创建ndarray对象

   > 1. 可以使用==ndarray==构造函数来创建，其构造函数有这几个参数：
   >    shape：多维数组的形状
   >
   > dtype：数组中元素的类型
   >
   > buffer：用于初始化数组的buffer，通常是一个array
   >
   > offset：buffer中用于初始化数组的首个数据的偏移
   >
   > order：'C'：行优先，'F'：列优先

   ~~~python
   #导包
   import numpy as np
   #调用ndarray构造函数
   np.ndarray(shape=,dtype,buffer=,offset=,order=)
   ~~~

   > 2. 也可以使用numpy的==array函数==，参数如下：
   >
   > - object：数组或嵌套的数列
   > - dtype：数组元素的数据类型，可选
   > - copy：对象是否需要复制，可选
   > - order：创建数组的样式，C为行方向，F为列方向，A为任意方向（默认）

   ~~~python
   np.array(object,dtype=None,copy=True,order=Node)
   
   #一般为
   my_list=[11,22,33,44,55]
   #将列表转化为ndarray
   arr2=np.array(my_list)
   print(arr2)
   print(type(arr2))
   
   """
   [11 22 33 44 55]
   <class 'numpy.ndarray'>
   """
   ~~~

   > ndarray()与array()的区别：
   > 二者结果都是一样的，array()只是为了方便创建

   > 3. 还可以使用==arange()函数==来创建ndarray
   >    格式：arange(起始,结束,步长,dtype=类型)
   >
   > ~~~python
   > arr3=np.arange(0,10,2,dtype=np.float32)
   > print(arr3)
   > print(type(arr3))
   > print(arr3.dtype)
   > 
   > """
   > [0. 2. 4. 6. 8.]
   > <class 'numpy.ndarray'>
   > float32
   > """
   > ~~~

   > 4. 还可以使用==随机函数==来创建：
   >
   >    - random.rand()生成0.0~1.0之间，包左不包右的 随机小数矩阵
   >    - random.randint(起始值,结束值,size=(行,列))生成指定范围，包左不包右的 随机整数矩阵
   >    - random.uniform(起始值,结束值,size=(行,列)) 生成指定范围，包左不包右的 随机小数矩阵
   >    - random.randn(行,列)生成正态分布矩阵
   >
   >    ~~~python
   >    #size可以指定个数,对于以下的函数（除了randn，这个只能指定形状）
   >    #在学习之后，我还得知一个函数random.normal(均值，方差，size=形状/个数)
   >    #这个函数可以生成指定的均值和方差，而randn只能生成均值为0，方差为1的标准正态分布
   >    
   >    #1.random.rand()生成0.0~1.0之间，包左不包有的 随机小数矩阵
   >    arr4=np.random.rand(3,5)
   >    print(arr4)
   >    print(type(arr4))
   >    
   >    """
   >    [[0.8378795  0.15631304 0.18612246 0.52165778 0.55383516]
   >     [0.84738122 0.95303973 0.87780889 0.86198001 0.45554538]
   >     [0.80060411 0.74813769 0.80271545 0.75700265 0.3065433 ]]
   >    <class 'numpy.ndarray'>
   >    """
   >    
   >    #2.random.randint(起始值,结束值,size=(行,列))生成指定范围，包左不包右的 随机整数矩阵
   >    arr5=np.random.randint(3,9,size=(2,6))
   >    print(arr5)
   >    print(type(arr5))
   >    
   >    """
   >    [[6 7 5 8 7 3]
   >     [6 3 3 7 6 3]]
   >    <class 'numpy.ndarray'>
   >    """
   >    
   >    #3.random.uniform(起始值,结束值,size=(行,列)) 生成指定范围，包左不包右的 随机小数矩阵
   >    arr6=np.random.uniform(3,9,size=(2,6))
   >    print(arr6)
   >    print(type(arr6))
   >    
   >    """
   >    [[6.66589458 8.85126136 4.98548747 3.79591941 5.12310909 6.03060153]
   >     [3.95038726 4.59794963 8.08373278 6.44572554 6.59845157 7.76140595]]
   >    <class 'numpy.ndarray'>
   >    """
   >    
   >    #4.random.randn(行,列),生成正态分布数组
   >    arr9=np.random.randn(3,5)
   >    print(arr9)
   >    
   >    """
   >    [[ 0.06460037  1.20496786 -2.55468562  0.95964065  1.50125696]
   >     [-0.07584459  0.87185031 -0.26986991 -0.84517614 -1.28265407]
   >     [ 0.67655409  0.40869937 -0.13051469  0.01427494 -0.25865572]]
   >    """
   >    ~~~

   

   > 5. 创建值为==标量==的多维数组：
   >    也就是多维数组里面的值都是常数：
   >
   > - 使用==列表推导式==来写：
   >   格式：my_list=[[标量 for _ in range(列数)] for _ in range(行数)]
   > - 使用==full()函数==来创建：
   >   格式：arr=np.full(shape=(行数,列数),fill_value=标量,dtype=np.float64)
   >
   > ~~~python
   > import numpy as np
   > #使用列表推导式
   > my_list=[[8 for _ in range(3)] for _ in range(4)]
   > print(my_list)
   > arr=np.array(my_list)
   > print(arr)
   > #使用full()函数
   > arr2=np.full(shape=(3,5),fill_value=8,dtype=np.float64)
   > print(arr2)
   > ~~~

3. numpy的==类型转化astype==

   > numpy中可以使用satype()来对ndarray进行类型转化（指的是元素类型，并且是生成新副本）
   >
   > ~~~python
   > #numpy的类型转化astype()
   > #创建ndarray对象
   > arr7=np.arange(0,10,2,dtype=np.int64)
   > print(arr7.dtype)
   > #将上述的arr7的nadarry对象的元素从 int64转化为float32
   > arr8=arr7.astype(np.float32)
   > print(arr8.dtype)
   > 
   > """
   > int64
   > float32
   > """
   > ~~~
   >
   
4. Numpy的==切片==

   > numpy的切片可以使用slice(起始值,终止值,步长)来切片，
   > 但是一般我们直接用索引的方式来切片，arr[起始值:终止值:步长]
   >
   > 对于多维数组来说：
   > arr[起始值:终止值:步长,起始值:终止值:步长]
   >
   > 注意：arr[行范围,列范围]
   >
   > ==注意都是包左不包右==
   >
   > ~~~python
   > arr=np.arange(1,13).reshape(3,4)
   > print(arr)
   > arr1=arr[:4:2,:4:2]
   > print(arr1)
   > 
   > """
   > [[ 1  2  3  4]
   >  [ 5  6  7  8]
   >  [ 9 10 11 12]]
   > [[ 1  3]
   >  [ 9 11]]
   > 行的话取的是第1行和第3行，列也是如此
   > """
   > ~~~
   >
   
5. numpy的==运算==：

   > 对于运算而言，只会生成新的ndarray

   > numpy的运算主要有四则运算：
   > 加：+，减：-，乘：*，整除：/->不是整除，会有小数
   > add()，subtract()，multiply()，divide(),在后面加上out可以指定给谁
   >
   > ==注意：==对于乘法而言：行列数一致与不一致是不同的：
   >
   > - 行列数一致：
   >   使用*和multiply()函数去进行操作，结果是对应元素相乘
   > - 行列数不一致：
   >   使用@和dot()函数去进行操作，结果是线性代数中的矩阵相乘
   >
   > ~~~python
   > import numpy as np
   > #定义数组
   > arr1=np.array([10,20,30,40])
   > arr2=np.arange(4)
   > 
   > #减法运算(按列相减)
   > print(arr1-arr2)
   > print('-'*34)
   > 
   > #加法运算(按列相加)
   > print(arr1+arr2)
   > print('-'*34)
   > 
   > #除法
   > print(arr2/arr1)
   > print(np.divide(arr2,arr1))
   > 
   > #矩阵乘法
   > #定义数组
   > arr3=np.array([[1,2,3],[4,5,6]])
   > arr4=np.array([[1,2,3],[4,5,6]])
   > 
   > #矩阵乘法，行列数一样(对应运算相乘即可)
   > print(arr3*arr4)
   > 
   > print('-'*34)
   > print(np.multiply(arr3,arr4))   #效果同上
   > 
   > print('-'*34)
   > #矩阵乘法，行列数不一致
   > arr5=np.array([[1,2,3],[4,5,6]])
   > arr6=np.array([[9,8],[6,5],[3,2]])
   > 
   > #行列数不一致时，相乘（A行=B列）
   > print(np.dot(arr5,arr6))
   > print('-'*34)
   > 
   > print(arr5.dot(arr6))   #效果同上
   > print('-'*34)
   > #语法糖
   > print(arr5 @ arr6)
   > ~~~

6. numpy==统计函数==：

   > 主要的==统计函数==有如下：
   >
   > - 1.sum：对数组中全部或某轴元素求和
   > -  2.mean：算数平均数(所有数加起来除以总个数->float64)
   > - 3.std,var：分别表示标准差和方差
   > - 4.min,max：最大值和最小值
   > - 5.cumsum：所有元素的累积和
   > - 6.cumprod：所有元素的累计积
   >
   > ~~~python
   > import numpy as np
   > arr1=np.arange(1,13).reshape(3,4)
   > 
   > #验证求和
   > print(np.sum(arr1))#78
   > print(np.sum(arr1,axis=0))  #0->列
   > print(np.sum(arr1,axis=1))  #1->行
   > 
   > #求平均
   > print(np.mean(arr1,axis=0))
   > 
   > #求方差，标准差
   > print(np.std(arr1))
   > print(np.var(arr1))
   > 
   > #最大值，最小值
   > print(np.max(arr1))
   > print(np.min(arr1))
   > 
   > #累加和(从第一个数一直加到最后一位数)
   > print(np.cumsum(arr1))
   > 
   > #累计积
   > print(np.cumprod(arr1))
   > 
   > """
   > 列求和
   > [15 18 21 24]
   > ----------------------------------
   > 行求和
   > [10 26 42]
   > ----------------------------------
   > 列求平均
   > [5. 6. 7. 8.]
   > ----------------------------------
   > 方差标准差
   > 3.452052529534663
   > 11.916666666666666
   > ----------------------------------
   > 最大值，最小值
   > 12
   > 1
   > ----------------------------------
   > 累加和
   > [ 1  3  6 10 15 21 28 36 45 55 66 78]
   > ----------------------------------
   > 累计积
   > [        1         2         6        24       120       720      5040
   >      40320    362880   3628800  39916800 479001600]
   > 
   > """
   > ~~~

7. numpy的==常用函数==：

   > 主要包括一些常用的取值，去重，排序

   > ==取值==：

   > - 天花板函数：ceil()->向上取整
   > - 地板函数：floor()->向下取整
   > - 四舍五入：rint()
   > - 绝对值：abs()
   > - 三元表达式：where(条件,值1,值2)
   >
   > ~~~python
   > print(np.ceil(arr1))    #天花板数->向上取整
   > print('-'*34)
   > 
   > print(np.floor(arr1))   #地板数->向下取整
   > print('-'*34)
   > 
   > print(np.rint(arr1))    #四舍五入
   > print('-'*34)
   > 
   > print(np.abs(arr1))     #绝对值
   > print('-'*34)
   > 
   > print(np.multiply(arr1,arr1))   #矩阵相乘(行列一致)
   > print('-'*34)
   > 
   > print(np.divide(arr1,arr1))     #矩阵相除(行列一致)
   > print('-'*34)
   > 
   > print(np.where(arr1>0,1,-1))    #类似于python中的三元表达式
   > print('-'*34)
   > 
   > """
   > 正态分布（np.random.randn(3,5)）
   > [[-0.84830432  1.56172433  0.80838176  0.24616877 -0.56764179]
   >  [-0.53572578 -0.25695664 -1.05809979 -1.03864827 -0.2583192 ]
   >  [ 1.21163921 -0.74849703  0.23846861  0.56017836 -0.47318278]]
   > ----------------------------------
   > 天花板
   > [[-0.  2.  1.  1. -0.]
   >  [-0. -0. -1. -1. -0.]
   >  [ 2. -0.  1.  1. -0.]]
   > ----------------------------------
   > 地板
   > [[-1.  1.  0.  0. -1.]
   >  [-1. -1. -2. -2. -1.]
   >  [ 1. -1.  0.  0. -1.]]
   > ----------------------------------
   > 四舍五入
   > [[-1.  2.  1.  0. -1.]
   >  [-1. -0. -1. -1. -0.]
   >  [ 1. -1.  0.  1. -0.]]
   > ----------------------------------
   > 绝对值
   > [[0.84830432 1.56172433 0.80838176 0.24616877 0.56764179]
   >  [0.53572578 0.25695664 1.05809979 1.03864827 0.2583192 ]
   >  [1.21163921 0.74849703 0.23846861 0.56017836 0.47318278]]
   > ----------------------------------
   > 三元表达式
   > [[-1  1  1  1 -1]
   >  [-1 -1 -1 -1 -1]
   >  [ 1 -1  1  1 -1]]
   > """
   > ~~~

   > ==去重，排序==：

   > - 去重函数：unique()，最终会转化为一维数组
   > - 排序函数：np.sort()，会生成新的副本
   > - 排序函数：ndarray对象.sort()，直接原地修改
   >
   > ~~~python
   > import numpy as np
   > arr1=np.array([[1,2,1],[2,3,5]])
   > print(arr1)
   > print('-'*34)
   > 
   > #对元素去重,返回新副本
   > arr2=np.unique(arr1)
   > print(f'arr1:{arr1}')
   > print('-'*34)
   > print(f'arr2:{arr2}')
   > 
   > #排序函数
   > arr3=np.array([11,33,22,44,66,55])
   > print(arr3)
   > print('-'*34)
   > #通过np.sort()来排序,返回新的副本
   > arr4=np.sort(arr3)
   > print(f'arr3:{arr3}')
   > print('-'*34)
   > print(f'arr4:{arr4}')
   > print('-'*34)
   > 
   > #通过数组对象.sort()来直接修改原数组
   > print(f'排序前 arr3:{arr3}')
   > arr3.sort()
   > print(f'排序后 arr3:{arr3}')
   > 
   > """
   > [[1 2 1]
   >  [2 3 5]]
   > ----------------------------------
   > arr1:[[1 2 1]
   >  [2 3 5]]
   > ----------------------------------
   > 去重：
   > arr2:[1 2 3 5]
   > ----------------------------------
   > [11 33 22 44 66 55]
   > ----------------------------------
   > arr3:[11 33 22 44 66 55]
   > ----------------------------------
   > 排序，新副本
   > arr4:[11 22 33 44 55 66]
   > ----------------------------------
   > 排序，原地修改
   > 排序前 arr3:[11 33 22 44 66 55]
   > 排序后 arr3:[11 22 33 44 55 66]
   > """
   > ~~~

8. numpy的==等比，等差数组==：

   > numpy是可以实现等比，等差数组的创建的：
   >
   > - 等比数组：
   >   logspace(起始值,终止值,个数)->注意，起始与终止值都是幂，以此来创建等比数列，找个默认底数为10（包左包右）
   >   可以通过base=底数，来更换底数；endpoint=False,是不包右
   >
   > - 等差数组：
   >   linspace(起始值,终止值,个数)->（包左包右）endpoint=False,是不包右
   >
   >   ~~~python
   >   arr1=np.logspace(0,3,5)
   >   print(arr1)
   >   print(arr1.dtype)
   >       
   >   arr2=np.logspace(0,3,4,base=2,dtype=np.int64)
   >   print(arr2)
   >   print(arr2.dtype)
   >    print('-'*34)
   >     #创建等差数列
   >     #endpoint=False,是不包右
   >     arr3=np.linspace(1,10,5,endpoint=False,dtype=np.int64)
   >     print(arr3)
   >     print(arr3.dtype)
   >       
   >     """
   >     以10为底的等比数组：
   >     [   1.            5.62341325   31.6227766   177.827941   1000.        ]
   >     float64
   >     ----------------------------------
   >     以2为底的等比数组
   >     [1 2 4 8]
   >     int64
   >     ----------------------------------
   >     等差数组
   >     [1 2 4 6 8]
   >     int64
   >     """
   >       
   >    ==数学知识点==：
   >       
   >   - 等差：
   >     通项公式：an=a1+(n-1)d
   >     求和公式：sn=n(a1+an)/2
   >       
   >   - 等比：
   >     通项公式：an=a1·q^(n-1)
   >     求和公式：sn=a1·(1-q^n)/(1-q)
   >   ~~~
   

## 拓展

1. numpy数组的操作：

   > 以下两个主要是==一维数组与多维数组的转化==

   > - reshape：不改变数据的条件下修改形状（将==一维数组转化为多维数组==）
   >   格式： numpy.reshape(arr, newshape, order='C')
   >   arr：需要修改的原数组
   >   newshape：需要修改成的形状
   >   order：按行修改还是按列修改：'C' -- 按行，'F' -- 按列，默认按行
   > - flatten：放回数组拷贝，对拷贝所作出的修改不会影响原数组->==将其化为一维数组==
   >   （将多维数组转化为一维数组）
   >   格式：ndarray对象.flatten(order='行/列')
   >   order：按行修改还是按列修改：'C' -- 按行，'F' -- 按列,默认按行
   >
   > ~~~python
   > import numpy as np
   > arr=np.arange(1,13)
   > print(arr)
   > 
   > #一维转多维
   > #np.reshape()去创建
   > arr2=np.reshape(arr,shape=(3,4))
   > 
   > #ndarray对象.reshape()对创建
   > arr3=arr.reshape(3,4)
   > print(arr2)
   > print(arr3)
   > 
   > #多维转一维
   > #默认按行转
   > print(arr2.flatten())
   > #按列转
   > print(arr2.flatten(order='F'))
   > """
   > 查看原数组
   > [ 1  2  3  4  5  6  7  8  9 10 11 12]
   > #转多维
   > [[ 1  2  3  4]
   >  [ 5  6  7  8]
   >  [ 9 10 11 12]]
   > [[ 1  2  3  4]
   >  [ 5  6  7  8]
   >  [ 9 10 11 12]]
   > 
   > #转一维，按行转
   > [ 1  2  3  4  5  6  7  8  9 10 11 12]
   > #按列转
   > [ 1  5  9  2  6 10  3  7 11  4  8 12]
   > """
   > ~~~
