# python算法练习_hot100

## 哈希

> 凡是需要频繁 “查找” 的地方，哈希表几乎都是首选。
>
> 哈希表可以将时间复杂度从普遍的O(n²)降到O(n)，以此来提高效率
>
> 遇到以下题目时，可以优先考虑哈希表：
>
> - 判断元素是否存在（数组去重、两数之和类）
>
> - 统计元素出现次数（词频统计、多数元素）
>
> - 建立双向映射关系（罗马数字转整数、字母异位词）
>
> - 缓存中间计算结果（记忆化搜索、动态规划优化）

1. 两数之和(T1)
   ~~~python
   class Solution:
       def twoSum(self, nums: List[int], target: int) -> List[int]:
           """
           边遍历，边查看，同时修改哈希表，达到降低时间复杂度
           同时拿到索引和值，以此来判断target-x是否在哈希表中，如果在，直接返回
           如果不在，将该值和索引放入哈希中，作为后续判断的依据
           """
           for j,x in enumerate(nums):
               if target-x in idx:
                   return [idx[target-x],j]
               idx[x]=j
   ~~~

2. 字母异位词分组(T49)
   ~~~python
   class Solution:
       def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
           #确定边界，如何给的列表没有值或只有一个值，则直接返回
           if (len(strs)==0 or len(strs)==1):
               return [strs]
           #做到这里说明列表里的数量大于1
           #创建空哈希
           idx={}
           #以此遍历每个值
           for i in strs:
               #获取排序后的字符串
               str_sort="".join(sorted(i))
               #如果排序号的字符串在哈希表中，则以列表的形式添加
               if str_sort in idx:
                   idx[str_sort].append(i)
               else:
                   #如果不在哈希表中，则以字典的形式添加，但需要注意的是，这里的值是列表类型
                   idx[str_sort]=[i]
           #最后返回哈希表中的值，以列表的形式
           return list(idx.values())
   ~~~

3. 最长连续序列（T128）
   ~~~python
   """
   在数据库里面有个说法：需要判断一组值是否连续时，我们可以通过值减索引来判断，如果所得值是相同的，说明属于同一组。这里也是如此，当x-i相同时，我将它放进哈希表中，同时以列表的形式存值，这样就可以实现获取最长序列。
   """
   class Solution:
       def longestConsecutive(self, nums: List[int]) -> int:
           #先考虑边界问题
           if not nums:
               return 0
           #走这里说明所给的数组有值
           #先对原数组去重
           my_set=set(nums)
           #在进行从小到达排序
           my_nums=sorted(list(my_set))
           #创建哈希表
           hashmap={}
           #设置最大长度,默认为0
           max_len=0
           #遍历每个值
           for i,x in enumerate(my_nums):
               #如果x-i在哈希表中，则添加该值
               if x-i in hashmap:
                   hashmap[x-i].append(x)
               else:
                   #如果不在，则添加该值进哈希表
                   hashmap[x-i]=[x]
               #判断结束，拿到列表，用于判断最长序列
               #获取当前值（也就是当前列表的长度）
               cur_list_len=len(hashmap[x-i])
               if cur_list_len>max_len:
                   max_len=cur_list_len
           #循环结束，说明每个值都遍历完了,并且最长序列值更新
           return max_len
   ~~~


## 双指针

1. 移动零(T283)
   ~~~python
   class Solution:
       def moveZeroes(self, nums: List[int]) -> None:
           """
           Do not return anything, modify nums in-place instead.
           """
           #获取数组长度
           nums_len=len(nums)
           #先考虑边界
           #如果数组长度为0或1，则无需操作
           if nums_len==0 or nums_len==1:
               print(nums)
           else:
               #走到这里，说明数组的元素大于1
               #设置快慢指针,快指针负责找非0值，慢指针负责守0值，默认都是从0开始
               slow=fast=0
               #开始循环，由于不知道要多少次，这里选择while
               while slow<=fast and slow<nums_len and fast<nums_len:
                   #如果慢指针是0，快指针是非0，我们需要进行值交换
                   if nums[slow]==0 and nums[fast]!=0:
                       #值交换
                       nums[slow],nums[fast]=nums[fast],nums[slow]
                       #慢指针+1
                       slow+=1
                   else:
                       #走这里说明慢指针不为0
                       if nums[slow]!=0:
                           slow+=1
                   #无论如何快指针一定要走
                   fast+=1
               print(nums)
   ~~~

   



