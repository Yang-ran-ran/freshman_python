# pandas知识

1. pandas概述:

   > pandas是一个基于Numpy的开源库，运用于数据分析、数据清洗等工作

2. 导入pandas:

   > ~~~ python
   > import pandas as pd
   > ~~~


## Series:
类似于表格中的一个列(column)，可以保存任何数据类型

>~~~python
>pandas.Series(data,index,dtype,name,copy)
>~~~
>
>- data:一组数据，可以是列表，元组，字典，ndarray,标量（也就是常量）（*）
>- index:数据索引标签，如果不指定就从0开始（*）
>- dtype:数据类型，按系统来
>- name:设置名称,就是给Series设置个名字，没啥用
>- copy:拷贝数据，默认为False
>
>~~~python
>import pandas as pd
>import numpy as np
>#1.创建Series对象，采用默认自增
>s1=pd.Series([1,2,3,4,5])
>print(s1)
>print('-'*34)
>
>#2.创建Series对象，采用自定义索引
>s2=pd.Series([1,2,3,4,5],index=['a','b','c','d','e'])
>print(s2)
>print('-'*34)
>
>#3.使用字典，元组创建Series对象
>s3=pd.Series((11,22,33,44,55))
>print(s3)
>print('-'*34)
>
>#4.字典形式
>s4=pd.Series({'a':1,'b':2,'c':3,'d':4,'e':5})
>print(s4)
>print('-'*34)
>
>#5.使用numpy来创建Series对象
>s5=pd.Series(np.arange(5))
>print(s5)
>print('-'*34)
>
>#6.使用标量来创建Series对象
>s6 = pd.Series(1., index=list("abcde"))
>print(s6)
>print('-'*34)
>
>"""
>0    1
>1    2
>2    3
>3    4
>4    5
>dtype: int64
>----------------------------------
>a    1
>b    2
>c    3
>d    4
>e    5
>dtype: int64
>----------------------------------
>0    11
>1    22
>2    33
>3    44
>4    55
>dtype: int64
>----------------------------------
>a    1
>b    2
>c    3
>d    4
>e    5
>dtype: int64
>----------------------------------
>0    0
>1    1
>2    2
>3    3
>4    4
>dtype: int64
>----------------------------------
>a    1.0
>b    1.0
>c    1.0
>d    1.0
>e    1.0
>dtype: float64
>----------------------------------
>"""
>~~~

1. Series的常用操作：

   > 可以支持索引获取元素和进行切片操作：
   >
   > ~~~python
   > s2=pd.Series([1,2,3,4])
   > print(s2[0])
   > print(s2[:3])
   > print(s2[[1,2,3]])#找出索引为1，2，3的索引和值
   > print(s2[s2>2])#找出大于2的索引和值
   > 
   > 1
   > ---------------
   > 0    1
   > 1    2
   > 2    3
   > dtype: int64
   > ---------------
   > 1    2
   > 2    3
   > 3    4
   > dtype: int64
   > ---------------
   > 2    3
   > 3    4
   > dtype: int64
   > ~~~
   >
   > 可以进行运算：
   > Series和ndarray一样可以进行四则运算，但是Series的操作是使用index的值来对其，而不是相对位置
   > 因此，如果存在未对齐的值，会标记为NaN
   >
   > ~~~python
   > s1=pd.Series(data=[i for i in range(6)],index=[i for i in 'ABCDEF'])
   > print(s1+s1)
   > print(s1[2:])
   > print(s1*s1)
   > print(s1/s1)
   > print(s1[2:]+s1[1:])#这个的话第一个值是NaN，因为第一个未对齐
   > 
   > """
   > A     0
   > B     2
   > C     4
   > D     6
   > E     8
   > F    10
   > dtype: int64
   > ----------------
   > C    2
   > D    3
   > E    4
   > F    5
   > dtype: int64
   > ----------------
   > A     0
   > B     1
   > C     4
   > D     9
   > E    16
   > F    25
   > dtype: int64
   > ----------------
   > A    NaN
   > B    1.0
   > C    1.0
   > D    1.0
   > E    1.0
   > F    1.0
   > dtype: float64
   > ----------------
   > B     NaN
   > C     4.0
   > D     6.0
   > E     8.0
   > F    10.0
   > dtype: float64
   > """
   > ~~~
   >
   > 获取索引列：
   > ~~~python
   > print(s1.index)
   > #Index(['A', 'B', 'C', 'D', 'E', 'F'], dtype='object')
   > ~~~
   >
   > 获取值：
   > ~~~python
   > print(s1.values)
   > #[0 1 2 3 4 5]
   > ~~~


## DataFrame

> DataFrame是pandas中的二维数据结构，可以看成是Excel表或者SQL表
> 它既有行索引又有列索引，可以查看是由Series组成的字典（共同用一个索引）
> 其中index用于指定行的label
>
> columns用于指定列的label

1. 二维ndarray:

   > DataFrame是一个二维的ndarray
   > ~~~python
   > df=pandas.DataFrame(data,index,columns,dtype,copy)
   > ~~~
   >
   > - data:一位数据（ndarray,series,map,list,dict等类型）
   > - index:索引值，或者可以成为行标签
   > - columns:列标签，默认是0,1,2...
   > - dtype:数据类型
   > - copy:拷贝数据，默认是False

2. data的准备：

   > ~~~python
   > #通过 字典+列表 的方式实现
   > #准备数据集
   > data={
   >  'name':['李白','杜甫','辛弃疾','王维'],
   >  'gender':['男','女','女','男'],
   >  'age':[22,54,53,65]
   > }
   > 
   > 
   > #通过 列表+元组 的方式实现
   > #准备数据集(每个元组=1行数据)
   > info=[
   >  ('刘亦菲','女',23),
   >  ('迪丽热巴','女',42),
   >  ('王志','男',25)
   > ]
   > 
   > 
   > #通过numpy的ndarray对象来创建dataFrame
   > arr1=np.arange(12).reshape(3,4)
   > df3=pd.DataFrame(arr1,index=['a','b','c'],columns=['A','B','C','D'])
   > 
   > """
   >  name gender  age
   > 0   李白      男   22
   > 1   杜甫      女   54
   > 2  辛弃疾      女   53
   > 3   王维      男   65
   > ----------------------------------
   >    name gender  age
   > 0   刘亦菲      女   23
   > 1  迪丽热巴      女   42
   > 2    王志      男   25
   > ----------------------------------
   >    A  B   C   D
   > a  0  1   2   3
   > b  4  5   6   7
   > c  8  9  10  11
   > ----------------------------------
   > """
   > 
   > ~~~

3. dataFrame的基本属性：

   ~~~python
   #shape维度 ，即：行列数
   print(df.shape)
   #(10, 5)
   
   #index:索引列
   print(df.index)
   #Index(['学生0', '学生1', '学生2', '学生3', '学生4', '学生5', '学生6', '学生7', '学生8', '学生9'], dtype='object')
   
   #columns:列名
   print(df.columns)
   #Index(['语文', '数学', '英语', '政治', '体育'], dtype='object')
   
   #values:数据值
   print(df.values)
   #就是将df中的数据以多维列表的形式呈现，二维ndarray数组
   """
   [[87 51 70 46 86]
    [90 83 87 51 50]]
   """
   
   #行列转置
   print(df.T)
   ~~~
   
4. 学生信息处理小案例：
   ~~~python
   """
   pandas的DataFrame之学生信息处理
   """
   import pandas as pd
   import numpy as np
   #生成10名学生，5门功课的成绩，成绩范围：40~100
   my_data=np.random.randint(40,101,size=(10,5))#包左不包右
   my_index=[f'学生{i}' for i in range(my_data.shape[0])]
   my_columns=['语文','数学','英语','政治','体育']
   df=pd.DataFrame(data=my_data,index=my_index,columns=my_columns)
   #如果前面定义好啦，后面要改的化，可以：
   #df.index=my_index
   #df.columns=my_columns
   print(df)
   ~~~

5. DataFrame基本函数：

   > - head(n)：查看前n行，不写n,默认前5行
   >
   > - tail(n)：查看后n行，不写n,默认后5行
   >
   > - info()：查看df对象的详细信息（行、列等）
   >
   > - describe()：查看df对象的描述信息
   >
   > - reset_index()：重置索引列，drop=False，默认值，不会删除原索引
   >   区别：drop=False，会在表头加上Index,drop=True，不会
   >
   > - set_index()：重新设置索引列
   >
   >   设置后这个表头会低一点，并且原索引会失效，这个会代替，当然可以通过参数保留
   >
   > - read_csv(路径)：打开CSV文件
   >
   > - drop(columns=['列名',axis=0,inplace=True])->删除列
   >
   >   axis=0:列，axis=1:行
   >   inplace=False:生成副本，也就是要有对象来接受
   >   inplace=True:在原来的基础上直接修改

   ~~~python
   """
   DataFrame的基本函数
   记忆：
       当我们要去修改index时，只能一起修改，不能够只对一个进行修改
       除非我们使用rename
   """
   
   #1.head(n),查看前n行数据
   print(df.head(5))
   print('-'*34)
   
   #2.tail(n),查看后n行数据
   print(df.tail(2))
   print('-'*34)
   
   #3.info(),查看df对象的详细信息
   print(df.info())
   print('-'*34)
   
   #4.describe(),查看df对象的描述性信息
   #比如条数、平均值、最值等
   print(df.describe())
   print('-'*34)
   
   #5.reset_index()，重置索引列,drop=False,默认值，不删除原索引
   #区别：drop=False,会在表头加上index,drop=True，则不会
   print(df.reset_index(drop=False))
   print('-'*34)
   
   
   #6.set_index():重新设置索引列
   #设置后，这个表头会比其它低一点
   # print(df.set_index('语文'))             #语文作索引
   print(df.set_index(['语文','英语']))      #英语作索引
   ~~~

6. DataFrame数据类型：

   ~~~python
   """
   Pandas数据类型和Python中差不多，只是由几个不太一样
   例如：Python：str->Pandas：object,Python:None->Pandas:NAN,nan,NaN(在新版中，只能使用pd.nan)
   Pandas还支持category分类类型，针对于分类数据操作更快，更节省内存
   """
   import pandas as pd
   import numpy as np
   #1.创建DataFrame对象
   df=pd.DataFrame({
       'name':[np.nan,'李白','杜甫','辛弃疾'],
       'gender':['女','男','男','女'],
       'age':[23,53,65,23]
   })
   #查看数据
   print(df)
   print('-'*34)
   
   #查看df对象的详细信息
   print(df.info())
   print('-'*34)
   #演示特殊类型：日期类型 datetime
   df2=pd.DataFrame(['2025-03-29','2025-09-11','2026-12-22'],dtype='datetime64[ns]')
   print(df2)
   print(df2.dtypes)
   print('-'*34)
   """
              0
   0 2025-03-29
   1 2025-09-11
   2 2026-12-22
   0    datetime64[ns]
   dtype: object
   """
   
   #演示日期差类型timedelta
   start_date=pd.to_datetime('2025-03-29')
   end_date=pd.to_datetime('2025-09-11')
   print(end_date-start_date)
   print(type(end_date-start_date))
   print('-'*34)
   """
   166 days 00:00:00
   <class 'pandas._libs.tslibs.timedeltas.Timedelta'>
   """
   
   #演示category类型
   s1=pd.Series(['男','女','保密'],dtype='category')
   print(s1)
   print(type(s1))
   print(s1.dtypes)
   """
   0     男
   1     女
   2    保密
   dtype: category
   Categories (3, object): ['保密', '女', '男']
   <class 'pandas.core.series.Series'>
   category
   """
   ~~~

7. DataFrame基本操作：
   
   > DataFrame可以按先行后列拿数据，也可以按先列后行拿数据，但是需要分清场景：
   >
   > - 直接使用方括号[]:只能先取列再取行(当然有时候还可以先行索引再列名)
   >
   >   > ```python
   >   > import pandas as pd
   >   > import numpy as np
   >   > 
   >   > df=pd.DataFrame(np.random.randint(1,10,size=(3,3)),columns=['A','B','C'])
   >   > print(df)
   >   > print('-'*34)
   >   > print(df['A'][0:3])
   >   > """
   >   > a    4
   >   > b    4
   >   > c    6
   >   > Name: A, dtype: int32
   >   > """
   >
   > 使用.loc来写：先行后列，全用【标签名】
   > 语法：df.loc[行筛选,列筛选]->闭区间
   >
   > > ```python
   > > df=pd.DataFrame(np.random.randint(1,10,size=(3,3)),columns=['A','B','C'],index=['a','b','c'])
   > > print(df)
   > > print('-'*34)
   > > print(df.loc[['a','b'],['A','C']])
   > > """
   > > A  C
   > > a  1  1
   > > b  7  4
   > > """
   >
   > - 使用.iloc来写：先行后列，全用【位置号】
   >  语法：df.iloc[行筛选,列筛选]->左闭右开
   >
   >   > ```python
   >   > df=pd.DataFrame(np.random.randint(1,10,size=(3,3)),columns=['A','B','C'],index=['a','b','c'])
   >   > print(df)
   >   > print('-'*34)
   >   > print(df.iloc[0:3,0:3])
   >   > """
   >   > A  B  C
   >   > a  8  7  5
   >   > b  5  1  3
   >   > c  4  3  1
   >   > """
   > - 还有一个写法是布尔筛选：
   >  单写一个，所有值为布尔值；嵌套写，可以作筛选
   >   格式：df[布尔条件,想要保留的列]
   >
   >   ~~~python
   >    print(df[(df>1)&(df<7)])
   >   """
   >      A    B    C
   >   a  5  2.0  4.0
   >   b  6  NaN  NaN
   >   c  2  NaN  6.0
   >   """
   >                       
   >   print(df.loc[(df['A']>1)&(df['A']<7),'A'])#这个值为NAN的并不会打印出来
   >   """
   >   a    5
   >   b    5
   >   Name: A, dtype: int32
   >   """
   >   ~~~
   >
   > 
   >
   > 
   
   ~~~python
   """
   该项目主要是演示DataFrame的基本操作
   """
   import pandas as pd
   import numpy as np
   #加载数据
   df=pd.read_csv(r'D:\数据分析\数分知识学习\pandas\stock_day.csv')
   # print(df)
   
   #移除无用的字段
   #axis=0:列，axis=1:行
   #inplace=False:生成副本，也就是要有对象来接受
   #inplace=True:在原来的基础上直接修改
   df.drop(columns=['ma5','ma10','ma20','v_ma5','v_ma10','v_ma20'],axis=0,inplace=True)
   print(df)
   print('-'*34)
   
   #查看详细信息
   print(df.info())
   print('-'*34)
   
   #查看统计信息
   print(df.describe())
   print('-'*34)
   
   #根据行列索引获取数据，先列后行,不可以先行后列
   #如果是单拿行或列的话，就是Series对象
   print(df['open']['2018-02-23'])
   
   #结合loc根据：行索引 和 列名 来获取元素
   #自己理解：行号->列索引；行索引->列名
   #格式：df.loc[行索引,列名]
   #格式:df.iloc[行索引(行号),列索引]
   print(df.loc['2018-02-27','high'])
   print(df.loc['2018-02-27':'2018-02-14',['open','high']])
   
   
   #结合iloc根据：行号和列索引来获取元素
   print(df.iloc[0:5,0:2])
   ~~~
   
8. Dataframe的排序：

   > - 先了解一下赋值操作：
   >   格式:df['列名']=值  或者  df.列名=值
   >
   >   使用'.'，必须确保列名内无空格，否则不能使用
   >
   > - 按值排序：
   >
   >   格式：sort_values(by='列名',ascending=True)
   >   细节：sort_values是==返回新的DataFrame对象==，ascending=True升序（默认），ascending=False是降序
   >
   > - 多值排序：
   >   格式：sort_values(by=['列名1','列名2],ascending=[False,True])
   >   按列名1降序排序，如果相同则按列名2升序排序
   >
   > - 按索引排序：
   >   格式：sort_index(ascending=True)
   >   默认ascending=True，按索引对表进行排序
   >
   > - Series对象也有sort_index(),sort_values()方法：
   >   其实就是取出DataFrame中的一列进行排序
   >   按照索引升序排序：
   >       df.列名.sort_index(ascending=True)
   >   按照值降序排序：
   >       df.列名.sort_values(ascending=False)
   >
   > ~~~python
   > #赋值操作
   > df['open']=23
   > df.close=12     #效果同上，但是如果列名有空格，不能使用
   > print(df)
   > 
   > #排序操作
   > #根据开盘价格排序
   > #sort_values会返回新的DataFrame
   > #升序
   > print(df.sort_values(by='open',ascending=True))
   > #降序
   > print(df.sort_values(by='close',ascending=False))
   > #基于开盘价降序排序，价格一样，基于单日最高价格（high）降序排序
   > print(df.sort_values(by=['open','high'],ascending=[False,False]))
   > print(df.sort_index(ascending=True))
   > 
   > #Series对象也有sort_index(),sort_values()方法
   > #按照索引升序排序
   > print(df.open.sort_index(ascending=True))
   > #按照值价格排序
   > print(df['open'].sort_values(ascending=False))
   > ~~~
   >
   
9. DataFrame运算和筛选

   > - 对于四则运算：
   >   +，-，*，/都可以执行
   >   格式：1.df.列名.add(值),sub(),mul(),div
   >               2.df.列名+值 或 -值 或 *值 或 /值
   >
   > - 对于逻辑运算：
   >   df.列名>值：这种都是产生布尔值
   >   因此想要拿到值，需要在外层再套一个df,
   >
   >   - 即：df[df.列名>值]     这种也用于单条件
   >   - 多条件：df[(df.列名>值)&(df.列名<值)]
   >     或者适合用query()函数来写：（使用query()函数可以用and/or/not）
   >     df.query('df.列名>值 & df.列名<值')
   >     如果要查找的值是中文，则需要加上双引号
   >     ==**如果要使用外面的变量,需要加上@**==
   >   - 固定值筛选：
   >     使用isin()函数：
   >     df.列名.isin([值1,值2])
   >   
   >   ==总结：统一使用query()函数来写，比较方便，其它了解即可==
   >   
   >   ~~~python
   >   #针对与 close列值+2处理
   >   print(df['close'].add(2))       #效果同下
   >   print(df.close+2)             #Series对象 和 数值运算 则Series中每个数值都会和该数字进行运算
   >         
   >   #针对于low列的值 -10 处理
   >   print(df.low.sub(10))
   >   print(df['low']-10)
   >         
   >   #逻辑运算
   >   print(df[df.open>23])
   >         
   >   #需求：筛选出 open列值>23 ,且<24的数据
   >   print(df[(df.open>23)&(df.open<24)])        #细节：多组判断记得加 小括号
   >         
   >   #可以通过query()函数，优化上述代码
   >   print(df.query('open>23 & open<24'))
   >         
   >   #固定值筛选，isin()
   >   #一般记住query就可以
   >         
   >   print(df[(df.open==23.53)|(df.open==23.71)])
   >   print(df.query('open==23.53|open==23.71'))
   >   print(df.query('open==23.53 or open==23.71'))       #效果同上，但不建议，因为其它操作不行
   >   print(df[df.open.isin([23.53,23.71])])
   >         
   >   #总结：掌握query()函数即可
   >   ~~~
   >
   
10. DataFrame==统计函数==：

   > 针对于DataFrame统计函数的学习：
   >
   > - 描述性函数describe()：查看个中信息
   > - count()：查看各列的总数（加上列名，即查看该列的）
   > - mean()：查看各列的平均值
   > - median()：查看各列的中位数
   > - min()：查看各列的最小值
   > - max()：查看各列的最大值
   > - std()：查看各列的标准差
   > - var()：查看各列的方差
   > - sum()：查看各列的总和
   > - cumsum()：查看各列的累加和
   >
   > ~~~python
   > import pandas as pd
   > 
   > df=pd.read_csv(r'D:\数据分析\数分知识学习\pandas\stock_day.csv')
   > df.drop(columns=['ma5','ma10','ma20','v_ma5','v_ma10','v_ma20'],axis=0,inplace=True)
   > 
   > #统计函数
   > #描述性统计函数
   > print(df.describe())    #查看各列的描述性 统计信息：个数、最大值、最小值、平均值、中位数、25%分位数、75%分位数
   > 
   > #统计函数 count(),mean(),median(),min(),max(),std(),var(),sum(),cumsum(),cumprod()
   > print(df.sum())             #针对于每类(DATFrame对象)进行求和
   > print(df.high.sum())        #针对于hign列（Series对象）进行求和
   > print(df.mean())            #针对于每列（DataFrame对象）进行求平均
   > print(df.median())           #针对于每列（DataFrame对象）进行求中位数
   > 
   > print(df.cumsum())          #针对于每列（DataFrame对象）进行求累计求和
   > 
   > ~~~

11. DataFrame==自定义函数apply()==：

    > pandas中常用自定义函数apply()来实现一些特殊要求
    > 格式：apply(func,axis=0/1)	->	0:行；1:列
    >
    > 同时也可以在apply()中使用lambda函数（重点）
    > 格式：apply(lambda 参数列表:返回值,axis=0/1)	->注意lambda里面可以写三元表达式
    >
    > ~~~python
    > #针对于自定义函数，进行操作
    > #需求：同时，获取到多列的最大值 和 最小值的差值，例如：open,close列
    > 
    > #思路一：
    > #自定义函数my_func来接受某列的数据马，计算该列的最大值和最小值，返回差值
    > def func(col):
    >     return col.max()-col.min()
    > 
    > #获取到open列和close列
    > print(df[['open','close']])
    > #print(df.loc[:,['open','close']])
    > #print(df.iloc[:,['open','close']])
    > #print(df.iloc[:,:3:2])      #效果同上
    > 
    > #通过apply()函数，调用上述的自定义函数，作用到指定列
    > print(df[['open','close']].apply(func,axis=0))      #axis=0:表示对 列 进行操作
    > #print(df[['open','close']].apply(func))             #:默认是对 列 进行操作
    > #print(df[['open','close']].apply(func,axis=1))      #axis=1:表示对 列 进行操作
    > 
    > #思路二：lambda函数
    > print(df[['open','close']].apply(lambda col:col.max()-col.min(),axis=0))
    > 
    > 
    > """
    > open     22.74
    > close    22.85
    > dtype: float64
    > """
    > ~~~

## pandas文件读写操作

1. ==csv与tsv文件==的读写操作:

   > 首先，我们要区分csv与tsv文件的不同点：
   > csv文件以','来分隔；tsv文件以'\t'来分隔
   >
   > - ==csv文件的读写==：
   >   读取格式：
   >   df.read_csv(r'文件路径',sep=',',usecols=[需要的列])
   >   写入格式：
   >   df.to_csv(r'文件路径 ',sep=',',index=False)->index=False表示不需要索引
   > - ==tsv文件的读写==：
   >   读取格式：
   >   df.read_csv(r'文件路径',sep='\t',index_col=0)->index_col=0表示给读取出来的tsv索引加上名字
   >   写入格式：
   >   df.to_csv(r'文件路径',sep='\t',index=True)->index=True表示需要索引
   >
   > ~~~python
   > import pandas as pd
   > 
   > #读取文件
   > #参数解释：参1：文件路径，参2：分隔符，参三：读取的列名
   > df=pd.read_csv(r'D:\数据分析\数分知识学习\pandas\stock_day.csv',sep=',',usecols=['open','high','close','low'])
   > # print(df.head())
   > 
   > #写入文件
   > #参数解释：参1：文件路径，参2：分隔符，参3：索引列（index=False->不要索引列）
   > # df.to_csv(r'./my_file.csv',sep=',',index=False)
   > # print('文件写入成功')
   > 
   > #还有一个比较特殊的文件tsv
   > #区别：csv文件使用','来做分隔；tsv文件使用'制表符\t'来做分隔
   > df[:5].to_csv(r'./my_file2.tsv',sep='\t',index=True)
   > print('文件写入成功')
   > 
   > #读取tsv文件
   > #参1：文件路径，参2：分隔符，参3：把索引为0的列（第一列）设置为索引
   > df2=pd.read_csv(r'./my_file2.tsv',sep='\t',index_col=0)
   > print(df2.head())
   > ~~~
   
2. ==msql的写入与读出==:

   > - 环境准备，首先需要安装pymsql与sqlalchemy这两个库
   >
   > ~~~python
   > pip install pymysql
   > pip install sqlalchemy
   > ~~~
   >
   > - 然后导包：
   >
   > ~~~python
   > import pymysql
   > from sqlalchemy import create_engine
   > ~~~
   >
   > - 接着准备数据（index_col=0，把第0列转化为行索引）
   >
   > ~~~python
   > data=pd.read_csv(r'D:\数据分析\数分知识学习\pandas\stock_day.csv',sep=',',usecols=['open','high','close','low'],index_col=0)
   > ~~~
   >
   > - 创建引擎对象
   >
   > ~~~python
   > engine=create_engine('mysql+pymysql://root:123456@localhost:3308/day01?charset=utf-8')
   > #数据库名+模块名://数据库用户名:密码@主机名:端口号/需要操作的数据库?编码方式
   > ~~~
   >
   > - 写入数据
   >
   > ~~~python
   > data.to_sql('my_table',engine,index=False,if_exists='append')
   > #参1：数据表名		#参2：引擎对象		#参3：是否把索引写入数据库
   > #参4：数据存在，则如何处理（append->添加；replace->替代）
   > ~~~
   >
   > - 读取数据
   >
   > ~~~python
   > sql_df=pd.read_sql('my_table',engine)
   > #参1：	数据表名		参2：引擎对象
   > ~~~

   > ==拓展==：
   >
   > 使用pymsql的原生来连接数据库并查看数据
   >
   > - 导包
   >
   > ~~~python
   > import pymysql
   > ~~~
   >
   > - 获取连接对象（python->mysql）
   >
   > ~~~python
   > conn=pymysql.connect(
   > host='localhost',
   > port=3308,
   > user='root',
   > password='123456',
   > database='day01',
   > charset='utf-8'
   > )
   > ~~~
   >
   > - 根据连接对象，获取游标对象
   >
   > ~~~python
   > cursor=conn.cursor()
   > ~~~
   >
   > - 定义sql语句
   >
   > ~~~python
   > sql='select open,high from my_table limit 5;'
   > ~~~
   >
   > - 执行sql语句
   >
   > ~~~python
   > cursor.execute(sql)
   > ~~~
   >
   > - 获取数据集
   >
   > ~~~python
   > result=cursor.fetchall()
   > ~~~
   >
   > - 遍历数据集
   >
   > ~~~python
   > for row in result:
   > 	print(row)
   > ~~~
   >
   > - 释放资源
   >
   > ~~~python
   > cursor.close()
   > ~~~

3. pandas==读写json文件==：

   > pandas文件读取json文件，主要要确定orient的读取格式
   >
   > - 读取：
   >
   > ~~~python
   > json_df=pd.read_json(r'D:\数据分析\数分知识学习\pandas\json演示.json',orient='records',lines=True,encoding='utf8')
   > #参1：文件路径	#参2：读取格式	#参3：是否按行读取	#参4：编码方式
   > ~~~
   >
   > - 写入：
   >
   > ~~~python
   > json_df.to_json(r'./my_file.json',orient='records')	#格式：[{},{},{}]
   > json_df.to_json(r'./my_file.json',orient='records',lines=True)	#格式：{} {} {}
   > json_df.to_json(r'./my_file.json')	#格式：columns:{...}
   > json_df.to_json(r'./my_file.json',orient='index')	#格式：index:{...}
   > ~~~

## pandas数据操作—增：

> 主要是用于==新增列==，以此来增加数据，有两种方式来：
>
> - 直接赋值->在原DataFrame上修改
> - assgin()函数->==生成一个新的DataFrame==，没有inplace
>
> ~~~python
> #导包
> import pandas as pd
> 
> #导入数据
> df=pd.read_csv(r'D:\数据分析\数分知识学习\pandas\1960-2019全球GDP数据.csv',encoding='gbk')
> # print(df.head())
> 
> #拷贝数据，为了方便后续操作
> df2=df[:5].copy()
> # print(df2)
> 
> 
> #通过直接赋值的方式来直接增加列
> # df2['col1']=23
> # df2['col1']=df['year']*2
> # df2['col1']=['xiaoming','xiaohong','xiaoli','xiaobing','xiaoxi']
> def func():
>     return 2026
> df2['col1']=func()
> # print(df2)
> 
> 
> #通过assign()函数来进行赋值,这个函数会生成一个新的DataFrame对象
> df3=df[:5].copy()
> #新增一行
> new_df3=df3.assign(col1=23)
> 
> #新增多行
> new_df3=df3.assign(
>     col1=23,
>     col2=df3['year']*2,
>     col3=['xiaoming','xiaohong','xiaoli','xiaoxi','xiaobing'],
>     col4=func()
> )
> print(new_df3)
> ~~~
>

## Pandas数据操作—删_去重

> - ==删除==：
>   主要是使用==drop()函数==实现，inplace=True，会删除原数据，同时不会返回DateFrame对象
>
>   - 删除行：
>     ~~~python
>     #删除行为0，2，4
>     #以下会返回DataFrame对象
>     df2=df.drop(index=[0,2,4])
>     print(df2.head())
>     #以下不会返回对象，并且原数据会直接修改
>     df.drop(index=[0,2,4],inplace=True)
>     ~~~
>
>   - 删除列：
>     ~~~python
>     #删除列为year,GDP
>     #以下会返回DataFrame对象
>     df2=df.drop(columns=['year','GDP'])
>     print(df2)
>     #以下不会返回对象，并且原数据会直接修改
>     df.drop(columns=['year','GDP'],inplace=True)
>     ~~~
>
> - ==去重==：
>   去重我们一般使用==drop_duplicates()函数==实现，inplace=True，才会删除原数据，并且不会返回DataFrame对象
>
>   ~~~python
>   #当我们的数据没有重复的时，我们可以先添加
>   #使用pd.concat([df1,df2])，即可实现
>   df=pd.concat([df1,df2])
>   #以下不会删除原数据
>   df3=df.drop_duplicates()
>   print(df3)
>   #以下会直接删除原数据，并且不会返回DataFrame对象
>   df.drop_duplicates(inplace=True)
>   ~~~

## pandas数据操作—修改

> 主要是使用==replace()函数==实现修改，inplace=True,才会修改原数据，并且不会返回对象
>
> - df.repalce({'列名':{'需要修改的值','修改后的值'}},inplace=True)
> - df.列名.replace('需要修改的值','修改后的值')->**不推荐**，而且返回也是Series对象
>
> ~~~python
> #新增列，也算是修改
> #使用assign()函数来新增，同时需要注意，这个函数没有inplace参数，只能返回对象
> df1=df.assign(
> col1=23,
> col2=32,
> col3='AI')
> print(df1)
> 
> #使用等号来修改，直接修改原数据
> df.GDP=23
> 
> #使用replace()函数修改，inplace=True才会直接修改原数据，并且不会返回对象
> #这种写法是链式写法，会返回Series对象，不推荐
> df.country.replace('美国','USA')
> #使用官方方式来写
> df.replace({'country':{'美国','USA'}})
> ~~~

## pandas数据操作—查找_排序

> 1. ==**查找：**==
>
>    - head()函数：默认查看开头前5条
>    - tail()函数：默认查看最后5条
>    - 行号查看
>    - 列名查看
>    - query()函数查看
>
>    ~~~python
>    #查看开头前5条
>    df.head()
>    #查看最后5条
>    df.tail()
>    #行号查看
>    df[:5]
>    df[1:10:2]
>    #列名查看
>    df['year']		->只能查一列，并且返回Series对象
>    df[['year']]	->可以查多列，并且返回DataFrame对象
>    #query()函数查看
>    df.query('country in ["中国","美国"] and year in [1990,2019]')
>    ~~~
>
> 2. ==**排序：**==
>
>    - 行号排序：sort_index
>    - 值排序：sort_values
>
>    ~~~python
>    #按行排序，并降序
>    df.sort_index(ascending=False)
>    #按值排序，并升序
>    df.sort_values('year',ascending=True)
>    #按多个值排序，值1相同，按值2排序
>    df.sort_values(by=['year','country'],ascending=[False,True])
>    ~~~
>
> 3. ==**rank()函数：**==
>
>    - 全部列排序（没啥用）：df.rank()
>    - ==按列排序,需要加上**参数method**：==
>      - min:取两个排名的最小值
>      - max:取两个排名的最大值
>      - average:取两个排名的平均值
>      - dense:与mysql中的rank_dense()一样
>      - 默认，不加参数method
>
>    ~~~python
>    #rank()函数排序
>    my_data={
>        '名字':['小明','小美','小强','小兰'],
>        '成绩':[100,90,90,80],
>    }
>    df_score=pd.DataFrame(data=my_data)
>    # print(df_score)
>    #每一列都会排名，没啥用
>    df_score.rank()
>                      
>    #带参排名
>    #min,max,average都是按排名来的，min:取两个排名的最小值；max:取两个排名的最大值；average:取两个排名的平均值
>    #dense与mysql中的rank_dense()窗口函数一样；默认的是平均值
>    df_score['排名_min']=df_score.成绩.rank(method='min',ascending=False)
>    df_score['排名_max']=df_score.成绩.rank(method='max',ascending=False)
>    df_score['排名_avg']=df_score.成绩.rank(method='average',ascending=False)
>    df_score['排名_dense']=df_score.成绩.rank(method='dense',ascending=False)
>    df_score['排名']=df_score.成绩.rank(ascending=False)
>    print(df_score)
>    ~~~
>

## pandas_缺失值处理

> Pandas==**缺失值处理**==分两种：
>
> - ==**删除**==：**dropna()函数**，不会修改原数据，加入inplace=True即可修改，默认删：axis=0,删行，axis=1,删列
>
> ~~~python
> #删除缺失值
> new_movie_df=movie_df.dropna()          #不会修改原数据，加入inplace=True即可，默认删：axis=0,删行，axis=1,删列
> new_movie_df=movie_df.dropna(axis=0)    #删行
> new_movie_df=movie_df.dropna(axis=1)    #删列
> print(new_movie_df.describe())
> ~~~
>
> - ==**填充**==：
>   填充之前先==判断==，**是否为缺失值：**
>
>   - 判断某列（的某个值）是否有缺失值：
>     pd.isnull(df对象)		#判断df对象的 每列的 每个值 是否为空（缺失值->无值）
>     pd.notnull(df对象)	     #判断df对象的 每列的 每个值 是否为不空（非缺失值->有值）
>   - 判断某列是否 包含缺失值的列：
>     np.all(pd.notnull(df对象))    #整列都是True->结果也是True,但凡有False->结果也是False,说明该列有缺失值
>
>   ==**填充固定值：**==
>   ==df.fillna(固定值)==：**不会修改原数据，加上inplace=True才会**
>
>   ~~~python
>   #填充固定值
>   new_movie_df=movie_df.fillna(23)
>   print(new_movie_df)
>             
>   #填充每列的平均值
>   new_movie_df=movie_df['Revenue (Millions)'].fillna(movie_df['Revenue (Millions)'].mean())
>   new_movie_df=movie_df['Metascore'].fillna(movie_df['Metascore'].mean())
>   print(new_movie_df)
>   ~~~
>
>   ==**for循环填充不同列不同值**==：
>   可以先使用df.columns来获取到每个列名，然后使用np.all(pd.notnull(col_name))
>
> ~~~python
> #使用for循环的方式，使用每列的品均值 来填充各列的缺失值
> #获取每个列名
> for col_name in movie_df.columns:
>     #判断某列是否有缺失值
>     #有缺失值就是False,加上not就是True，进循环
>     #注意这个地方，pd.notnull()函数是返回布尔的Series对象
>     #这个np.all()是进行全部判断，有一个False就是False，只有全部都是True才是True
>     if not np.all(pd.notnull(movie_df[col_name])):
>         #用该列的平均值来填充
>         movie_df[col_name].fillna(movie_df[col_name].mean(),inplace=True)
> print(movie_df)
> ~~~
>
> - ==**替换**==:（补充，对于不规则的值，我们需要替换它为np.nan）
>   我们可以使用df.replace()函数来进行替换操作
>
> ~~~python
> #替换
> #获取数据
> wis_df=pd.read_csv("https://archive.ics.uci.edu/ml/machine-learning-databases/breast-cancer-wisconsin/breast-cancer-wisconsin.data",)
> #查看数据
> # print(wis_df.head(25))
> #替换不规则的值为np.nan
> wis_df.replace('?',np.nan,inplace=True)
> print(wis_df.head(25))
> ~~~
>

## pandas_数据合并

> Pandas==**数据合并**==有两个函数：
>
> - **pd.concat([df1,df2],axis=0/1,join='outer'/'inner')函数参数：**
>   ==可以连接多个，并且行列都可以合并，但是无法指定字段合并==
>
>   参1：两个DataFrame对象
>   参2：axis=0:列，axis=1：行，其实可以写成rows/columns
>   参3：join='outer'（默认）满外连接；join='inner'：内连接（这两个与mysql一样），但是注意，没有left right
>
> ~~~python
> import pandas as pd
> df=pd.read_csv(r'D:\数据分析\数分知识学习\pandas\1960-2019全球GDP数据.csv',encoding='gbk')
> # 查看数据
> # print(df.head())
> 
> df1=df[:10]
> df2=df[10:20]
> #将df1和df2按列连接(也就是默认)
> # new_df=pd.concat([df1,df2])
> # new_df=pd.concat([df1,df2],axis=0)
> 
> #按行合并
> # new_df=pd.concat([df1,df2],axis=1)
> # new_df=pd.concat([df1,df2],axis='columns')  #效果同上
> 
> #修改df2的行索引，再进行合并
> df2.index=[0,1,2,3,4,15,16,17,18,19]
> # new_df=pd.concat([df1,df2],axis=1)                       #满外连接
> new_df=pd.concat([df1,df2],axis=1,join='inner')      #内连接
> 
> print(new_df)
> ~~~
>
> - **pd.merge(left,right,how='outer/inner/left/right',on='字段')**
>   ==只能进行行合并，可以指定字段==
>
>   参1：left:左表
>   参2：right:右表
>   参3：how:连接方式，outer外连接，inner：内连接,left,right：左，右连接
>   （外连接=左表全集+右表全集+交集）
>
>   参4：on：连接字段
>
> ~~~python
> #准备数据集
> df1=pd.DataFrame({
>     'key1':['k0','k0','k1','k2'],
>     'key2':['k0','k1','k0','k1'],
>     'A':['A0','A1','A2','A3'],
>     'B':['B0','B1','B2','B3'],
> })
> df2=pd.DataFrame({
>     'key1':['k0','k1','k1','k2'],
>     'key2':['k0','k0','k0','k0'],
>     'C':['C0','C1','C2','C3'],
>     'D':['D0','D1','D2','D3'],
> })
> #查看数据
> print(df2)
> 
> #默认，不指定连接方式以及字段，默认inner
> new_df=pd.merge(df1,df2)
> new_df=pd.merge(df1,df2,how='inner',on='key1')
> 
> #演示满外连接(左表全集+右表全集+交集)
> new_df=pd.merge(df1,df2,how='outer',on='key1')
> new_df=pd.merge(df1,df2,how='outer',on=['key1','key2'])
> 
> #演示左连接
> new_df=pd.merge(df1,df2,how='left',on=['key1','key2'])
> print(new_df)
> ~~~

## Pandas_数据分组聚合

> Pandas==**数据分组聚合**==主要是掌握groupby().agg()即可
>
> **格式：**df.groupby(['分组字段1','分组字段2']).agg({'列名1':'聚合函数名1','列名2':'聚合函数名2'})
>
> **变形：**df.groupby(['分组字段1','分组字段2'])['列名1','列名2'].聚合函数    ->这种适用于只计算**一种聚合函数**
>
> 还有一个函数需要注意，这个函数是用来==获取分组后的值：==**get_group(('分组字段值1','分组字段值2‘))**
>
> ~~~python
> import pandas as pd
> 
> #获取数据
> df=pd.read_csv(r'D:\数据分析\数分知识学习\pandas\uniqlo.csv')
> #查看数据
> print(df.head())
> 
> #场景1：按照单列分组
> print(df.groupby(['city']))       #DataFrameGroupBy->DataFrame分组对象
> print(df.groupby('city'))           #细节：如果分组列只有1个，中括号可以省略不写
> 
> #场景2：按照多列分组
> print(df.groupby(['city','channel']))      #DataFrameGroupBy->DataFrame分组对象
> 
> #场景3：如何获取某个分组的数据
> print(df.groupby(['city','channel']).get_group(('北京','线下')))      #一个分组的信息
> print(df.groupby(['city','channel']).get_group(('上海','线上')))        #另一个分组的信息
> 
> #场景4：分组+聚合（聚合字段只有1个）
> #需求：根据 城市 和 销售渠道分组，计算：销售金额
> print(df.groupby(['city','channel']).agg({'revenue':'sum'}))      #DataFrame对象
> print(df.groupby(['city','channel'])['revenue'].sum())              #Series对象
> print(df.groupby(['city','channel'])[['revenue']].sum())              #DataFrame对象
> 
> #场景5：分组+聚合（聚合字段右2个，聚合操作相同）
> #需求：根据城市 和  销售渠道分组，计算销售金额，订单数量 总和
> print(df.groupby(['city','channel']).agg({'revenue':'sum','order':'sum'}))
> print(df.groupby(['city','channel'])[['revenue','order']].sum())
> 
> #场景6：分组+聚合（聚合字段有2个，聚合操作不同）
> #需求：根据城市 和 销售渠道分组，分别计算：销售金额的平均值，成本的总和
> print(df.groupby(['city','channel']).agg({'revenue':'mean','unit_cost':'sum'}))
> ~~~
>

## Pandas_分组过滤

> Pandas==**分组过滤**==主要掌握df.groupby().filter(lambda x:)即可
> 注意：这里面的lambda x指的是除分组字段以外的所有列（DataFrame对象）
>
> **格式：**df.groupby(['分组字段1','分组字段2 ']).filter(lambda x:x)		->此处x是除分组字段以外的所有列
>
> ~~~python
> import pandas as pd
> 
> #导入数据
> df=pd.read_csv(r'D:\数据分析\数分知识学习\pandas\uniqlo.csv')
> #查看数据
> print(df.head())
> 
> #需求：按城市分组，查询每组销售金额平均值大于200的全部数据
> #细节：lambda中的x指的是除分组字段以外的所有字段（DataFrame对象）
> print(df.groupby('city').filter(lambda x:x.revenue.mean()>200))
> #等价写法
> #变形:先拿到分组再拿到需要的列，使用filter过滤，注意这里的lambda x指的就是该列
> print(df.groupby(['city']).revenue.filter(lambda x:x.mean()>200))
> 
> #上述操作等价于
> print(df.query('city in ["北京","南京"]'))
> ~~~

## Pandas_透视表

> ==**Pandas透视表与交叉表**==是分组聚合的优化，一般我们用透视表，因为交叉表的底层就是透视表
>
> **格式：**df.povit(index='分组字段1',columns='分组字段2',values='数据值',aggfunc='需要进行的操作名')
>
> 参1：分组字段（充当行索引）	参2：分组字段（充当关系）	参3：数据值（提供数据）
>
> 参4：平均值等操作
>
> ~~~python
> import pandas as pd
> 
> #交叉表演示
> data={
>     '性别':['男','女','男','女','男','女','女','男'],
>     '购买':['是','否','是','是','否','否','是','否'],}
> df=pd.DataFrame(data)
> # print(df)
> #创建交叉表
> crosstab=pd.crosstab(df['性别'],df['购买'])
> print(crosstab)
> 
> 
> #透视表演示
> data={
>     '性别':['男','女','男','女','男','女'],
>     '购买':['是','否','是','是','否','否'],
>     '金额':[100,150,200,130,160,120]
> }
> df=pd.DataFrame(data)
> print(df)
> print(df.pivot_table(index='性别',columns='购买',values='金额',aggfunc='mean'))
> #变形(使用分组聚合，对于透视表来说，类似于行列转化)
> print(df.groupby(['性别','购买']).agg({'金额':'mean'}))
> 
> 
> #案例需求：根据城市，销售渠道分组，计算销售金额总和
> df=pd.read_csv(r'D:\数据分析\数分知识学习\pandas\uniqlo.csv')
> print(df.head())
> 
> #先使用分组聚合来写(as_index=False:取消二级索引，使分组字段与其它字段一样)
> print(df.groupby(['city','channel'],as_index=False).agg({'revenue':'sum'}))
> #再使用透视表来写
> print(df.pivot_table(index='city',columns='channel',values='revenue',aggfunc='sum'))
> #使用交叉表来写（其实交叉表的底层就是透视表pivot_table）
> crosstab=pd.crosstab(index=df['city'],columns=df['channel'],values=df['revenue'],aggfunc='sum')
> print(crosstab)
> ~~~
>

## RFM案例

RFM案例：

RFM：客户价值分群模型，基于三个核心指标衡量用户价值

R：recency：最近消费时间
F：Frequency：消费频次
M：monetary：消费金额

主要的思路：
我们需要对RFM这三个指标了解，然后通过分组来得到这三个指标，但是我们发现对原数据进行分组，无法得到这三个的指标值，我们则需要添加新的列来实现。

我们新对分析节点来新增列，即：拿到每一年的最后一天

我们是通过每年指定一个分析指标，因此，我们提取每个数据的年份来新增一列作为参考，方便后续分组

到现在，我们可以通过ID与年份分组，得到消费金额，消费频次，但是对于最近消费时间我们还不是很好确定，因此我们再新增一列，这一列表示：订单时间与分析节点的时间差，这样我们可以得到天数，以此我们可以通过年份和ID来得到最近消费时间。

从案例中学习到的新知识点：

- ```python
  #从excel中读取所有的表(多张表，读取出来是字典形式:{'2015':df,'2016':df...})
  #参1：excel表名
  #参2：需要从excel中读取的表
  sheet_dict=pd.read_excel(r'D:\数据分析\数分知识学习\pandas\sales.xlsx',sheet_name=sheet_names)
  ```

- ```python
  # 将4张表压缩成一张表,垂直合并
  #concat()需要列表，我们将sheet_dict.values()转化成列表后，还需要将最后一张表去除
  #同时，我们注意到数据的索引是原先的，我们需要对索引进行处理,ignore_index:将原先索引忽略，生成新索引
  df_merge=pd.concat(list(sheet_dict.values())[:-1],ignore_index=True)
  ```

- ```python
  #取出每个日期的年份，方便后续的处理
  #新增一列year（此处将datetime类型的值取出并只取出year，使用dt.year）
  df_merge['year']=df_merge['提交日期'].dt.year
  
  
  #从数据中，我们发现date_interval中有days，这样对后续处理数据，并不方便，我们需将其转化为int64类型
  #注意dt.days只用于timedetla类型（即：时间差）（day用于datetime类型）
  df_merge['date_interval']=df_merge['date_interval'].dt.days
  ```

- ```python
  #划分区间
  #思路1：指定区间数，系统自动划分
  #注意，cut函数包右不包左
  # pd.cut(rfm_gb['r'],bins=3).unique()      #三分法，指定三个区间
  #参1：数据      参2：区间数或区间范围     参3：所在区间的值（此处是评分）
  
  #思路2：指定区间范围，自动划分区间（确定n个区间，需要n+1个数）
  r_bins=[-1,79,255,365]      #取分位数
  f_bins=[0,2,5,130]          #2,5是通过与业务部门讨论出来的
  m_bins=[1,69,1199,206252]   #取分位数
  rfm_gb['r_label']=pd.cut(rfm_gb['r'],bins=r_bins,labels=[3,2,1])
  rfm_gb['f_label']=pd.cut(rfm_gb['f'],bins=f_bins,labels=[1,2,3])
  rfm_gb['m_label']=pd.cut(rfm_gb['m'],bins=m_bins,labels=[1,2,3])
  #查看数据
  rfm_gb
  
  
  #实际开发的思路，完整版
  r_bins=[-1,79,255,365]      #取分位数
  f_bins=[0,2,5,130]          #2,5是通过与业务部门讨论出来的
  m_bins=[1,69,1199,206252]   #取分位数
  #labels中是可以使用列表推导式的，在后面如果我们需要使用其它分法时，只需要改上面的数据即可
  rfm_gb['r_label']=pd.cut(rfm_gb['r'],bins=r_bins,labels=[i for i in range(len(r_bins)-1,0,-1)])
  rfm_gb['f_label']=pd.cut(rfm_gb['f'],bins=f_bins,labels=[i for i in range(1,len(f_bins))])
  rfm_gb['m_label']=pd.cut(rfm_gb['m'],bins=m_bins,labels=[i for i in range(1,len(m_bins))])
  #查看数据
  rfm_gb
  ```

## Pandas与seaborn绘图

pandas与seaborn绘图，都是基于matplotlib，但是更简洁

1. Pandas绘图：
   其实只需要再操作好的数据上进行绘图操作即可

   ~~~python
   #需求1：绘制图形，展示 产葡萄酒最多的10个产地信息
   #我们按产地分组，以评分来进行统计（选无缺失值的列）
   #思路1：按分组再聚合
   # df.groupby('province',as_index=False).agg({'points':'count'}).sort_values('points',ascending=False).head(10)
   
   #思路2：value_counts()函数：按分组值来进行数量统计（只适用于一个分组字段、一个聚合字段，且为count的情况）
   df['province'].value_counts().head(10)
   
   
   #开始绘图
   # df['province'].value_counts().head(10).plot.line()    #画折线图
   # df['province'].value_counts().head(10).plot()         #这个为折线图的语法糖
   df['province'].value_counts().head(10).plot.bar(figsize=(10,8),color=['r','g','b','pink','yellow','gray'],fontsize=15)       #柱状图
   
   
   #实际开发中的绘图
   #我们需要将参数进行封装
   kw_args=dict(figsize=(10,8),color=['r','g','b','pink','yellow','gray'],fontsize=15)
   #再进行绘图操作(**为拆包操作，)
   df['province'].value_counts().head(10).plot.bar(**kw_args)
   # df['province'].value_counts().head(10).plot.line(**kw_args)
   
   
   #需求2：展示 产葡萄酒最多的10个产地的占比
   #首先计算出前10个产葡萄酒最多的产地，并计算出其产的葡萄酒数量
   # df['province'].value_counts().head(10)
   #再计算出总共葡萄酒的数量
   # len(df)
   # df.shape[0]       #效果同上
   #最后计算出占比
   # (df['province'].value_counts().head(10)/df.shape[0]).plot.bar(**kw_args)  #柱状图
   # (df['province'].value_counts().head(10)/df.shape[0]).plot(**kw_args)        #折线图
   (df['province'].value_counts().head(10)/df.shape[0]).plot.pie(**kw_args,autopct='%1.1f%%')
   
   
   #需求3：展示 每个评分的葡萄酒种类（个数）
   # df.points.value_counts().sort_index()
   #绘图
   # df.points.value_counts().sort_index().plot(**kw_args)                 #折线图
   # df.points.value_counts().sort_index().plot.area(**kw_args)            #面积图
   df.points.value_counts().sort_index().plot.bar(**kw_args)               #柱状图
   ~~~

2. seaborn绘图：
   与pandas不同的是，seaborn具有更强大的功能（其散点图用的比较多）
   直方图：

   ~~~python
   #导包
   import matplotlib.pyplot as plt     #底层需要matplotlib
   import seaborn as sns
   
   #加载数据（分为在线与离线）
   # df=pd.read_csv(r'D:\数据分析\数分知识学习\pandas\tips.csv')       #离线方式
   df=sns.load_dataset('tips')                                     #在线方式（tips是sns中的数据集）
   df
   
   
   #开始绘图（大致都是这样的流程）
   #创建画布（当我们需要比较精细的图时）
   fig,ax=plt.subplots(figsize=(10,8))
   
   #绘图
   #参1：数据      参2：x轴数据     参3：分组字段
   sns.histplot(df,x='total_bill',hue='sex')
   
   #添加标题
   ax.set_title('男女总账单比例',fontsize=15)
   
   #实现图像
   plt.show()      #得到最纯净的图
   ~~~

   散点图：

   ~~~python
   #seaborn的散点图主要有:scatterpolt,regplot,jointplot
   #scatterplot:主要绘制散点图
   #regplot:主要绘制带拟合回归线的散点图
   #jointplot:主要绘制具有边值的图
   
   #绘制画布
   fig,ax=plt.subplots(figsize=(10,8))
   
   #需求：查看总账单与消费之间的关系
   #参1：数据集     参2：x轴数据     参3：y轴数据     参4：分组字段（该题未要求）hue='sex'
   # sns.scatterplot(data=df,x='total_bill',y='tip')
   #regplot函数是没有hue字段的，无法进行分类
   # sns.regplot(data=df,x='total_bill',y='tip')        #带拟合回归线的散点图（fit_reg=False可以取消拟合线）
   #我们可以使用lmplot()函数来替代，效果一样，但是有分组字段hue
   #sns.lmplot(data=df,x='total_bill',y='tip',hue='sex')
   sns.jointplot(data=df,x='total_bill',y='tip',kind='hex')  #kind是绘制类型，默认scatter，可以指定其它图形
   
   #添加标题
   ax.set_title('总账单与消费关系',fontsize=15)
   
   #显示图形
   plt.show()
   ~~~
   
   箱线图/小提琴图：
   
   ~~~python
   #箱线图
   #需求：查看就餐类型与消费总金额的离群值
   #IQR:四分位距   Inter Quartile Range
   #IQR=Q3-Q1(Q1:箱子的下边线；Q3：箱子的上边线，中线为：中分位距)
   #箱上线与最高线距离：1.5*IQR
   #箱下线与最低距离：1.5*IQR
   #最高线与最低线以外的值，都是离群值，但是我们一般考虑上面的离群值
   
   #绘制画布
   fig,ax=plt.subplots(figsize=(10,8))
   
   sns.boxplot(data=df,x='time',y='total_bill')
   
   plt.show()
   
   
   
   #小提琴图
   #参1：数据集     #参2：x轴数据        #参3：y轴数据        #参4：分组      #参5：切割
   sns.violinplot(data=df,x='time',y='total_bill',hue='sex',split=True)
   plt.show()
   ~~~
   
