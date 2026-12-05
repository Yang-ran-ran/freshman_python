# 数据结构与算法--python

## 数据结构与算法概述：

1. 数据结构与算法的==作用==是什么？

   - 大大提升程序的性能
   - 面试高频考点

2. 什么是==数据结构==？

   - 存储、组织数据的方式->线性结构、非线性结构

3. 什么是==算法==？

   - 为了实现业务目的的各种方式
   - 解决问题的思路和方法
   - 具有独立性

4. 算法的==特性==：

   - 有输入：要有数据才能体现算法，才能执行
   - 有输出：得输出结果，才能体现其效果
   - 有穷性：不能一直运行，得有条件结束，才能输出
   - 确定性：每一步没有歧义
   - 可行性：为了解决业务所使用，就是为了可行

5. 如何衡量**算法的优劣**：

   - ==**大O标记法**==：将次要条件省略，最终形成得1个表达式
     **主要条件**：随着问题规模变化而==变化==的
     **次要条件**：随着问题规模变化而==不变==的
     ==注意==：一般来说，我们只关注最高次，在无特殊说明时，我们以最坏时间复杂度来评判

6. 常见的**时间复杂度**：

   > 从**最优到最坏**分别是：
   > O(1)->O(logn)->O(n)->O(nlogn)->O(n²)->O(n³)
   > 常数阶->对数阶->线性阶->线性常数阶->平方阶->立方阶

## 数据结构分类

1. 线性结构：

   > **特点**：每个节点有1个前驱，1个后继节点

   - 顺序表：

     > **特点**：存储空间是连续的
     > **例如**：栈、队列
     >
     > **存储方式**：
     >
     > - 一体式存储：数据区和信息区在一起
     > - 分离式存储：数据区和信息区分开存储

   - 链表：

     > **特点**：存储空间不连续
     >
     > **例如**：单向链表、双向链表、单向循环链表、双向循环链表

2. 非线性结构：

   > **特点**：每个节点有多个前驱、多个后继节点
   >
   > **例如**：树、图

## 顺序表的存储方式

- 解释：顺序表有 数据区 和 信息区两部分组成

- 特点：

  - 数据区和信息区在一起的->==一体式存储==(**扩容时只能整体搬迁**)
  - 数据区和信息区分开存储的->==分离式存储==(**可以直接让信息区指向新的数据区即可，不用整体搬迁**)

- 顺序表扩容策略：

  > 思路一：每次增加固定容量：**拿时间换空间**

  > 思路二：每次扩容、容量翻倍：**拿空间换时间**

## 链表的实现

> 我们将从节点类，链表类，判断链表是否未空，链表长度，头插，尾插，任意位置插，删除，查找，遍历，这10个 部分来讲解
>
> **创建节点类：**
>
> ~~~python
> #1.定义节点类
> class SingleNode:
>     #重写init魔法方法
>     def __init__(self,item):
>         self.item=item      #数值域
>         self.next=None      #地址域（这个是系统自动生成的，不需要手动传）
>     #重写str魔法方式，打印类属性
>     def __str__(self):
>         return(f'该节点的数值域为:{self.item},地址域为:{self.next}')
> ~~~
>
> **创建链表类：**
>
> ~~~python
> #2.定义链表类
> class SingleLinkedList:
>     #重写init魔法方法
>     def __init__(self,node=None):
>         self.head=node  #默认参数，node=None，有节点则为第一个节点，无节点则为None
> ~~~
>
> **判断链表是否为空：**
>
> ~~~python
> #2.1  is_empty(self)          链表是否为空
> def is_empty(self):
>     #思路：如果头节点为空，则返回False，否则为True
>     #写法1：
>     # if self.head is None:
>     #     return True
>     # else:
>     #     return False
> 
>     #写法2：
>     # return True if self.head is None else False
> 
>     #写法3：
>     return self.head is None    #head有值就是True,无值None,就是False
> ~~~
>
> **判断链表长度：**
>
> ~~~python
> #2.2  length(self)            链表长度
> def length(self):
>     #创建游标cur（游标为当前节点），默认为头节点
>     cur=self.head
>     #创建计数器,有一个节点就+1
>     count=0
>     #循环遍历整个链表
>     while cur:
>         #只要进来了，就说明有节点，计数器+1
>         count+=1
>         #游标下移，拿到后一个节点
>         cur=cur.next        #相当于把下一个节点的地址给到了cur,也就是指向了下一个节点
>     #当循环结束，意味着链表遍历完，返回链表长度
>     return count
> ~~~
>
> **遍历链表：**
>
> ~~~python
> #2.3  travel(self)            遍历整个链表
> def travel(self):
>     #创建游标cur（游标为当前节点），默认为头节点
>     cur=self.head
>     #循环遍历链表
>     while cur:
>         #打印当前节点的数值域
>         print(f'当前节点的数值域为:{cur.item}')
>         #修改当前节点，游标指向下一个节点
>         cur=cur.next
> ~~~
>
> **头插：**
>
> ~~~python
> #2.4  add(self,item)          链表头部添加元素
> def add(self,item):
>     #创建一个新节点
>     new_node=SingleNode(item)
>     #注意，这两个顺序不能改变，否则就找不到节点了
>     #让新节点的地址域指向 原来头节点
>     new_node.next=self.head
>     #让头节点指向新节点
>     self.head=new_node
>     print(f'{new_node.item}添加成功')
> ~~~
>
> **尾插：**
>
> ~~~python
> #2.5  append(self,item)       链表尾部添加元素
> def append(self,item):
>     #封装新节点
>     new_node=SingleNode(item)
>     #判断头节点是否为空,True为空，False为非空
>     if self.is_empty():
>         self.head=new_node
>     else:
>         #能走到这里，说明不为空
>         #创建游标cur(游标为当前节点)，默认为头节点
>         cur=self.head
>         #遍历链表
>         while cur.next:
>             cur=cur.next
>         #走到最后一个节点,将地址域指向新节点的地址
>         cur.next=new_node
>     print(f'{new_node.item}添加成功')
> 
> ~~~
>
> **任意位置插入：**
>
> ~~~python
> #2.6  insert(self,pos,item)   指定位置添加元素
> def insert(self,pos,item):
>     #先判断pos是否合法
>     if pos<=0:
>         #说明位置不合法，我们将元素插到前面
>         self.add(item)
>     elif pos>=self.length():
>         #说明位置不合法，我们将元素查到尾部
>         self.append(item)
>     else:
>         #走到这里，说明pos合法
>         #先做到需要插入节点的前一个节点位置
>         count=0             #相当于索引（但是链表是没有索引这个概念的）
>         cur=self.head       #创建游标（表示当前节点），默认是头节点
>         while count<pos-1:
>             #如果进来了，我们将游标下移，指向下一个节点
>             cur=cur.next
>             #计数器加一
>             count+=1
>         #到这里说明已经找到了插入节点的前一个节点，准备插入
>         #封装新节点
>         new_node=SingleNode(item)
>         #先将新节点的地址域指向原来位置节点的地址
>         new_node.next=cur.next
>         #将游标所在节点的地址域指向新节点的地址
>         cur.next=new_node
>         #节点插入成功
>         print(f'{new_node.item}插入成功')
> ~~~
>
> **删除：**
>
> ~~~python
> #2.7  remove(self,item)       删除节点
> def remove(self,item):
>     #创建游标cur(表示当前节点)，默认是头节点
>     cur=self.head
>     #设置游标（当前节点）的前驱
>     pre=None
>     #开始循环，找我们需要删除的节点
>     while cur:
>         #判断是否为我们需要删除的节点
>         if cur.item==item:
>             #走到这里，说明是我们需要删除的节点
>             #判断是否为头节点
>             if cur==self.head:
>                 #说明删除节点为头节点，直接删除，让头节点指向当前节点的下一个节点
>                 self.head=cur.next
>                 #让当前节点指向None
>                 cur.next=None
>             else:
>                 #走到这里，说明不是头节点
>                 #让当前节点的前驱指向 当前节点的后继
>                 pre.next=cur.next
>                 #当前节点指向None
>                 cur.next=None
>             #直接返回，结束程序
>             print(f'{cur.item}删除成功')
>             return
>         #如果不是需要删除的节点
>         else:
>             #先让当前节点的前驱指向当前节点
>             pre=cur
>             #然后再让当前节点指向后一个节点（游标后移）
>             cur=cur.next
>     #循环出来了，就说明没有找到需要删除的节点
>     print(f'{item}未找到，请检查')
> ~~~
>
> **查找：**
>
> ~~~python
> #2.8  search(self,item)       查找节点是否存在
> def search(self,item):
>     #创建游标cur（表示当前元素），默认未头节点
>     cur=self.head
>     #进入循环，找元素
>     while cur:
>         #判断当前元素是否为我们需要查找的元素
>         if cur.item==item:
>             print(f'{cur.item}找到了')
>             return True
>         #如果不是，游标下移
>         cur=cur.next
>     #如果出循环了，说明没有找到元素
>     print(f'{item}未找到')
>     return False
> ~~~
>
> **测试：**
>
> ~~~python
> #3.测试
> if __name__ == '__main__':
>     # #创建节点对象
>     # node1=SingleNode(10)
>     # print(node1)
>     # #创建链表对象
>     # my_linkedlist=SingleLinkedList(node1)
>     # print(my_linkedlist)
> 
> 
>     #完整测试
>     #1.创建节点类
>     node1=SingleNode('小明')
> 
>     #2.创建链表类，并将上述节点作为头节点
>     my_linkedlist=SingleLinkedList(node1)
>     #创建空链表，为了测试is_empty()函数
>     # my_linkedlist=SingleLinkedList()
> 
>     #3.测试is_empty()函数
>     print(my_linkedlist.is_empty())
>     print('-'*34)
> 
>     #6.测试ass()函数
>     my_linkedlist.add('小红')
>     my_linkedlist.add('白白')
>     print('-'*34)
> 
>     #测试append()函数
>     my_linkedlist.append('李白')
>     my_linkedlist.append('杜甫')
>     print('-'*34)
> 
>     #测试insert()函数
>     my_linkedlist.insert(-3,'王维')               #索引不合法，头插
>     my_linkedlist.insert(10,'辛弃疾')        #索引不合法，尾插
>     my_linkedlist.insert(2,'武则天')         #索引合法，插入
>     print('-'*34)
> 
>     #测试remove()函数
>     my_linkedlist.remove('王维')
>     my_linkedlist.remove('辛弃疾')
>     my_linkedlist.remove('武则天')
>     my_linkedlist.remove('嬴政')
>     print('-'*34)
> 
>     #测试search()函数
>     my_linkedlist.search('嬴政')
>     print('-'*34)
> 
>     #4.测试length()函数
>     print(my_linkedlist.length())
>     print('-'*34)
> 
>     #5.测试travel()函数
>     my_linkedlist.travel()
>     print('-'*34)
> ~~~

## 排序算法

> 稳定性算法：具有相同关键字的记录经过排序后，==相对位置保持不变==，这样的算法是稳定性算法
>
> 稳定性算法与不稳定性算法主要分为：
>
> - **不稳定算法：**选择排序，快速排序，希尔排序，堆排序
> - **稳定算法：**冒泡排序，插入排序，归并排序，基数排序
>
> **以下为各大排序：**
>
> - ==**冒泡排序：(bubble_sort)**==
>   相邻元素两两比较，大的往后走，这样第一轮比较完毕后，最大值就在最大索引处，重复此动作，直至排序完成
>
>   要素：
>
>   1. 比较的总轮数				列表长度-1
>   2. 每轮比较的总次数                        列表长度-1-轮数（索引，从0开始）
>   3. 谁和谁比较                                    j和j+1位置的元素
>
>   优化前：
>        最坏时间复杂度为：O(n²)
>        最优时间复杂度为：O(n²)
>
>    优化后：
>        最坏时间复杂度为：O(n²)
>
>   ​     最优时间复杂度为：O(n)
>
> - ==**选择排序：（selection_sort）**==
>
>   待排序的数据元素中选出最小（或最大）的一个元素，存放在序列的起始位置
>
>   要素：
>
>   1. 比较的总轮数：			    列表长度-1
>   2. 每轮比较的总次数：                     i+1,列表长度
>   3. 谁和谁比较（交互）                     i和min_index
>
>   时间复杂度：
>       最坏时间复杂度为：O(n²)
>
>   ​    最忧时间复杂度为：O(n²)
>
> - ==**插入排序：（insert_sort）**==
>   将一个数据插入到已经排好序的有序数据中，从而得到一个新的、个数加一的有序数据，算法适用于少量数据的排序
>   要素：
>
>   1. 比较的总轮数				  列表长度-1
>   2. 每轮比较的总次数                           range(i,0,-1)
>   3. 谁和谁比较                                       j和j-1
>
>   时间复杂度：
>       最坏时间复杂度为：O(n²)
>
>   ​    最优时间复杂度为：O(n)
>   
> - ==**快速排序：(quick_sort)**==
>
> - 快速排序：
>   通过不断以分界值为中心，一直将比分界值小的分在左边，大的放在右边，以此不断递归，达到排序
>   时间复杂度：
>       最坏时间复杂度：O(n²)
>       最优时间复杂度：O(nlog n)
>
> ~~~python
> """
> 本案例演示：
>     冒泡排序操作：
>         相邻元素两两比较，大的往后走，这样第一轮比较完毕后，最大值就在最大索引处，重复此动作，直至排序完成
>          要素：
>          1. 比较的总轮数				            列表长度-1
>          2. 每轮比较的总次数                      列表长度-1-轮数（索引，从0开始）
>          3. 谁和谁比较                           j和j+1位置的元素
>     时间复杂度：
>         优化前：
>             最坏时间复杂度：O(n²)
>             最优时间复杂度：O(n²)
>         优化后：（通过添加标记，来实现提前终止）
>             最坏时间复杂度：O(n²)
>             最优时间复杂度：O(n)
>     拓展：
>         外循环的-1:-1是为了最后那个元素不需要自己和自己交换，提高效率
>         内循环的-1：-1是为了索引不越界
>         内循环的-i：-i是为了不需要再比较已经排好序的数字，提高效率
> 
>     选择排序操作：
>         待排序的数据元素中选出最小（或最大）的一个元素，存放在序列的起始位置
>          要素：
>          1. 比较的总轮数				           列表长度-1
>          2. 每轮比较的总次数                      i+1,列表长度
>          3. 谁和谁比较                           i和min_index
>     时间复杂度：
>         最坏时间复杂度：O(n²)
>         最优时间复杂度：O(n²)
>     拓展：
>         外循环的-1：-1是为了最后那个元素不需要自己和自己交换，提高效率
> 
>     插入排序：
>         将一个数据插入到已经排好序的有序数据中，从而得到一个新的、个数加一的有序数据，算法适用于少量数据的排序
>         要素：
>         1.比较的总轮数                            列表长度-1
>         2.每轮比较的总次数                         range(i,0,-1)
>         3.谁和谁比较                              j和j-1
>     时间复杂度：
>         最坏时间复杂度：O(n²)
>         最忧时间复杂度：O(n)
> 
>     快速排序：
>         通过不断以分界值为中心，一直将比分界值小的分在左边，大的放在右边，以此不断递归，达到排序
>     时间复杂度：
>         最坏时间复杂度：O(n²)
>         最优时间复杂度：O(nlog n)
> """
> #冒泡排序
> def bubble_sort(my_list:list)->list:
>     #获取列表的长度
>     list_len=len(my_list)
>     #外层循环控制总轮数（-1是为了最后那个元素不需要自己和自己交换）
>     for i in range(list_len-1):
>         #设置标记flag，如果内层循环没有变化，我们直接跳出
>         flag=True
>         #内循环控制总次数（-1是为了索引不越界，-i是为了不需要再比较已经排好序的数字）
>         for j in range(list_len-1-i):
>             #交互的过程
>             if my_list[j]>my_list[j+1]:
>                 #进来了，就说明有需要交互的数字，将flag变为False
>                 flag=False
>                 my_list[j],my_list[j+1]=my_list[j+1],my_list[j]
>         #如果内层循环没有交互数字，说明已经是有序的了，则直接跳出循环
>         if flag:
>             break
>     return my_list
> 
> #选择排序
> def selection_sort(my_list:list)->list:
>     #获取列表长度
>     list_len=len(my_list)
>     #外层循环控制总轮数
>     for i in range(list_len-1):
>         #设置最小元素索引，默认为当前i所在的元素索引
>         min_index=i
>         #内循环控制总次数
>         for j in range(i+1,list_len):
>             #如果当前值小于最小值，就交换将最小值的索引赋值为当前元素索引值
>             if my_list[j]<my_list[min_index]:
>                 min_index=j
>         #如果i!=min_index时，说明发生了交换，需要将最小值换到最前面（即：i与min_index的值进行交换）
>         if i!=min_index:
>             my_list[i],my_list[min_index]=my_list[min_index],my_list[i]
>     return my_list
> 
> #插入排序
> def insert_sort(my_list:list)->list:
>     #获取列表长度
>     list_len=len(my_list)
>     #外层循环控制总轮数
>     for i in range(1,list_len):
>         #内层循环控制总次数
>         for j in range(i,0,-1):
>             #具体的比较过程
>             if my_list[j]<my_list[j-1]:
>                 my_list[j],my_list[j-1]=my_list[j-1],my_list[j]
>             else:
>                 #走到这里，说明，已经排好序了，直接进行下一轮即可
>                 break
>     return my_list
> 
> #快速排序
> def quick_sort(my_list:list,start:int,end:int):   #开始时，start=0.end=长度-1
>     #如果start>=end,就说明递归结束
>     if start>=end:
>         return
>     #获取左右指针，靠指针来进行排序，不要用start,end
>     left=start
>     right=end
>     #获取分界值，开始的分界值默认为start所在元素
>     mid=my_list[left]
>     #开始循环，找到分界值所在位置
>     while left<right:
>         #再次循环，将值进行分开，大于分界值的放在右边
>         while left<right and my_list[right]>=mid:
>             #如果分界值右边的值大于它，则不做操作，右指针左移
>             right-=1
>         #走到这里说明，右边的值小于分界值，需要放在分界值左边
>         #直接覆盖，因为分界值已经记录在mid中了
>         my_list[left]=my_list[right]
>         #再次循环，将值分开，小于分界值的放在左边
>         while left<right and my_list[left]<=mid:
>             left+=1
>         #走到这里，说明左边的值大于分界值
>         my_list[right]=my_list[left]
>         #将分界值给到left
>         my_list[left]=mid
>         #通过递归，处理分界值左侧数据
>         quick_sort(my_list,start,left-1)
>         #通过递归，处理分界值右侧数据
>         quick_sort(my_list,right+1,end)
> 
> 
> if __name__ == '__main__':
>     #定义测试列表
>     my_list=[3,5,1,9,6,2]
>     #测试冒泡排序
>     print(bubble_sort(my_list))
>     #测试选择排序
>     print(selection_sort(my_list))
>     #测试插入排序
>     print(insert_sort(my_list))
>     #测试快速排序,先排序
>     quick_sort(my_list,0,len(my_list)-1)
>     #在打印
>     print(my_list)
> 
> ~~~

## 查找算法

> 二分查找：
>
> 概述：属于查找类算法，相对效率比较高，时间复杂度为：O(log n)
>
> 前提：列表必须有序
>
> 分类：
>
> - 递归版
> - 普通版
>
> ==**查找原理：**==
>
> 1. 比较 要查找的元素 和 列表中值，如果一样就返回True，程序结束
> 2. 如果 要查找的元素 比 中值小，去前半段（中值前）查找
> 3. 如果 要查找的元素 比 中值大， 去后半段（中值后）查找
> 4. 重复上述操作，直至找完，如果都找完了，还没有找到，就返回False
>
> ~~~python
> """
> 本案例演示：
>     二分查找：
>         概述：
>             属于查找类算法，相对效率比较高，时间复杂度为：O(log n)
>         前提：
>             列表必须时有序的
>         原理：
>             1.比较 要查找的元素 和 列表中值，如果一样就返回True，程序结束
>             2.如果 要查找的元素 比 中值小，去前半段（中值前）查找
>             3.如果 要查找的元素 比 中值打，去后半段（中值后）查找
>             4.重复上述动作，直至找完，如果都找完了，还没有找到，就返回False
>     二分查找递归版：
>     二分查找普通版：
> """
> #二分查找递归版
> def binary_search_recursion(my_list:list,target:int)->bool:
>     """
>     该函数用于查找指定数据是否在列表中
>     :param my_list: 待查找的列表
>     :param target: 需要查找的数据
>     :return: True：在，False：不在
>     """
>     #获取列表长度
>     list_len = len(my_list)
>     #判断列表是否为空
>     if list_len==0:
>         #列表为空，直接返回False
>         return False
>     #获取列表中值索引
>     mid=list_len//2
>     #判断
>     if my_list[mid]==target:
>         #说明找到了，直接返回True
>         return True
>     elif my_list[mid]<target:
>         #当中值小于目标值，取后半部分
>         #注意，这里不会产生索引越界，因为切片规则为，如果索引>列表长度，返回空列表[]
>         return binary_search_recursion(my_list[mid+1:],target)
>     else:
>         #当中值大于目标值，取前半部分
>         #注意，这里不会产生索引越界，因为切片规则为，如果索引>列表长度，返回空列表[]
>         return binary_search_recursion(my_list[:mid],target)
>     #走到这里说明，没有找到，返回False（理论上来说，是不会走到这里的，但是为逻辑严谨，这里加上）
>     return False
> 
> 
> #二分查找普通版
> def binary_search(my_list:list,target:int)->bool:
>     """
>     该函数用于查找指定数据是否在列表中
>     :param my_list: 待查找的列表
>     :param target: 查找的数据
>     :return: True：在，False：不在
>     """
>     #设置start与end，表示开头与结尾
>     start=0
>     end=len(my_list)-1
>     #循环的去查找指定值是否在列表中
>     #循环条件为start<=end，只有当他们错位时，循环结束
>     #这样同时也可以去掉列表的空值判断
>     while start<=end:
>         #获取中间值
>         # mid=(start+end)//2
>         #优化，上述可能会值太大
>         mid=(end-start)//2+start
>         #进行判断
>         if my_list[mid]==target:
>             #找到了，直接返回
>             return True
>         elif my_list[mid]<target:
>             #中间值小于目标值
>             #改变开始start为mid+1
>             start=mid+1
>         else:
>             #中间值大于目标值
>             #改变结束end为mid-1
>             end=mid-1
>     #循环出来，就说明没有找到
>     return False
> 
> #测试
> if __name__ == '__main__':
>     my_list=[1,4,6,9,11,44,55,77,79,84,97]
>     #测试递归版二分查找
>     print(binary_search_recursion(my_list,100))
>     #测试普通版二分查找
>     print(binary_search(my_list,77))
> ~~~

## 树

> **树是一种非线性结构** 
>
> **树的术语：**
>
> - 节点的度：一个节点含有子节点的个数 称为该节点的度
> - 树的度：一棵树中，最大节点的度 称为树的度
> - 叶节点或终端节点：度为零 的节点
> - 父亲节点会父节点：若一个节点含有子节点，则这个节点称为 其子节点的父节点
> - 孩子节点或子节点：一个节点含有的子树的根节点 称为该节点的子节点
> - 兄弟节点：具有相同父节点的节点 互称为兄弟节点
> - 节点的层次：从根节点开始定义起，根为第1层，根的子节点为第2层，以此类推
> - 树的高度或深度：树中节点的最大层次
> - 堂兄弟节点：父节点在同一层的节点互为堂兄弟
> - 节点的祖先：从根到该节点所经分支上的所有节点
> - 子孙：以某节点为根的字数中任一节点都称为该节点的子孙
> - 森林：由m（m>0）课互不相交的树的集合称为森林
>
> **树的特点：**
>
> 1. 每个节点都有零个或多个子节点
> 2. 没有父节点的节点称为根节点
> 3. 每一个非根节点有且只有一个父节点
> 4. 除了根节点外，每个子节点可以分为多个不交互的子树
> 5. 没有子节点的节点称为叶子节点
>
> **二叉树：**每个节点最多含有两个子树的树 称为二叉树
>
> - 完全二叉树：对于一颗二叉树，假设其深度为d(d>1).除了第d层外其它各层的节点数均已达到最大值，且第d层所有节点从左向右连续紧密排序，这样的二叉树称为完全二叉树（人话：除最后一层外，都是满节点，最后一层也是按顺序，从左到右排序）
> - 满二叉树：整棵树都是满节点
> - 平衡二叉树(AVL树)：当且仅当任何节点的两棵子树的高度不大于1的二叉树（防止树退化成链表）
>
> **二叉树的存储方式：**顺序存储（节省空间），链式存储（方便查找）->采用节点(item,lchild,rchild)方式
>
> ==**二叉树的特点：**==
>
> 1. 在二叉树的第i层上最多有2^(i-1)个节点（i>0）
> 2. 深度为k的二叉树最多有2^k-1个节点（k>0）
> 3. 对于任意一棵二叉树，如果其叶节点数为N0，而度数为2的节点总数为N2,则N0=N2+1
> 4. 最多有n个节点的完全二叉树的深度必为log2(n+1)
> 5. 对完全二叉树，若从上至下、从左至右编号，则编号为i的节点，其左孩子编号必为2i,其右孩子编号必为2i+1，其父节点的编号必为i//2（i=1时为根，除外）

## 二叉树的实现

> **节点类创建**
>
> ~~~python
> #创建节点类
> class Node:
>     #重写魔法方法init
>     def __init__(self,item):
>         self.item=item      #元素域（也就是数据）
>         self.lchird=None    #左子树
>         self.rchird=None    #右子树
>     #重写魔法方法str
>     #需要返回值
>     def __str__(self):
>         return f'该节点的元素域为：{self.item}，左子树为：{self.lchird}，右子树为：{self.rchird}'
> ~~~
>
> **树类创建：**
>
> ~~~python
> #创建树类
> class BinaryTree:
>     #重写魔法方法init
>     #此处需要将root=None,不传参时，默认为None
>     def __init__(self,root=None):
>         self.root=root
> ~~~
>
> **添加节点：**
>
> ~~~python
> #添加节点
> def add(self,item):
>     #首先，将元素封装成节点
>     node=Node(item)
>     #判断树的根节点是否为空
>     if self.root is None:
>         #是空的话，我们就将节点添加成根节点
>         self.root=node
>         return
>     #到这里，说明根节点不为空
>     #设置队列，将根节点加入进去
>     queue=[]
>     queue.append(self.root)
>     #通过循环，不断遍历，直至找到空节点
>     while True:
>         #将队列的首个节点作为开始(不断的取出节点，以此来达到找到空节点的效果)
>         new_node=queue.pop(0)
>         #判断该节点的左节点是否为空
>         if new_node.lchird is None:
>             #如果左节点为空，就添加并返回
>             new_node.lchird=node
>             return
>         else:
>             #到这里，说明左节点不为空
>             #将左节点添加进队列中，方便后面使用
>             queue.append(new_node.lchird)
>         #判断右节点是否为空
>         if new_node.rchird is None:
>             #如果右节点为空，就添加并返回
>             new_node.rchird=node
>             return
>         else:
>             #到这里，说明右节点不为空
>             #将右节点添加进队列中，方便后面使用
>             queue.append(new_node.rchird)
> ~~~
>
> **广度优先：**
>
> ~~~python
> #广度优先遍历（一层一层遍历BSF）
> def breadth_travel(self):
>     #判断树是否为空
>     if self.root is None:
>         #如果为空，直接返回
>         return
>     #如果不为空
>     #创建队列，将根节点添加进队列
>     queue=[]
>     queue.append(self.root)
>     #循环，直到找到空节点
>     #循环的条件是，队列还有节点
>     while len(queue)>0:
>         #进来之后，取出队列的第一个节点
>         node=queue.pop(0)
>         #取出来之后，记得打印
>         print(node.item,end=' ')
>         #通过该节点来判断，左右孩子是否存在
>         if node.lchird is not None:
>             #左孩子不为空，添加进队列
>             queue.append(node.lchird)
>         #判断右孩子是否为空
>         if node.rchird is not None:
>             #右孩子不为空，添加进队列
>             queue.append(node.rchird)
> ~~~
>
> **深度优先：**
>
> ~~~python
>  #深度优先之前序遍历（根左右）
>  def preorder(self,root):
>      #判断根节点是否不为空
>      if root is not None:
>          #直接打印根节点
>          print(root.item,end=' ')
>          #递归，将左节点传入
>          self.preorder(root.lchird)
>          #递归，将右节点传入
>          self.preorder(root.rchird)
> 
>  #深度优先之中序遍历（左根右）
>  def inorder(self,root):
>      # 判断根节点是否不为空
>      if root is not None:
>          # 递归，将左节点传入
>          self.inorder(root.lchird)
>          # 直接打印根节点
>          print(root.item, end=' ')
>          # 递归，将右节点传入
>          self.inorder(root.rchird)
> 
>  #深度优先之后序遍历（左右根）
>  def postorder(self,root):
>      # 判断根节点是否不为空
>      if root is not None:
>          # 递归，将左节点传入
>          self.postorder(root.lchird)
>          # 递归，将右节点传入
>          self.postorder(root.rchird)
>          # 直接打印根节点
>          print(root.item, end=' ')
> ~~~

