# 力扣之mysql

## 针对于查询唯一值和重复值（585）

>对于查询一个表中唯一值和重复值，我们可以分组来实现
>
>~~~mysql
>#查询唯一值
>select * from 表 group by 列 having count(列)=1
>
>#查询重复值
>select * from 表 group by 列 having count(列)>1
>~~~
>
>对应于力扣的585题：
>同时在这道题中，我还学会了concat()函数：
>可以将两个列拼在一起来进行判断
>
>concat(列1,'分隔符',列2)

## 针对于查看连续n条数据以及分组压缩问题(601)

> 对于需要查找连续n条数据，或者是对于分组后，数据条数压缩了，无法拿到想要值问题
>
> ~~~mysql
> # Write your MySQL query statement below
> /*
> 1.同级的子查询不能使用其别名->可以使用CTE来解决
> 2.连续值->使用窗口函数来标记（id-窗口函数列）
> 3.分组后，相同数据会被压缩成一条，无法拿到原id->使用子查询，外层拿到分组值
> 拿到分组压缩后的值，结合where来匹配查找
> */
> 
> with t as (select *,
> id-row_number() over(order by id ) as id_rn
> from Stadium
> where people>=100)
> select id,visit_date,people
> from t
> where t.id_rn in 
> (select id_rn
> from t
> group by t.id_rn
> having count(id_rn)>=3
> );
> ~~~
>

## 针对于连列问题或者是交手问题(602)

> 针对于两列合成一列，或者是交手问题（我和你交手，拿你和我也交手了）
>
> ~~~mysql
> # Write your MySQL query statement below
> 
> /*
> 1.union all可以竖向合并
> 2.对于分组，我们可以求分组字段和聚合函数（一定要记住）
> 你就记住，分组后，不仅有字段，聚合函数等也都有了
> */
> -- select uid id,count(uid) num
> -- from
> -- (select requester_id as uid from RequestAccepted 
> -- union all
> -- select accepter_id  as uid from RequestAccepted
> -- )t
> -- group by uid
> -- order by num desc
> -- limit 0,1;
> 
> 
> /*
> 对于拓展来说，如果最多的人数是多个，我们可以使用窗口函数来写
> */
> with t as
> (select uid id,count(uid) num
> from
> (select requester_id uid from RequestAccepted
> union all
> select accepter_id  uid from RequestAccepted) c
> group by uid),
> r as (select id,num,
> dense_rank() over(order by num desc) as dk
> from t
> )
> select id,num
> from r
> where dk=1;
> ~~~
>

## 奇偶数顺序查询（626）

> 针对于先查偶数，再查奇数这类问题，可以使用如下方式：
> ~~~mysql
> /*
> 先通过case when then来对于奇偶数的id变换
> 再通过窗口函数来对id作排序
> */
> select row_number() over(order by id) id,
> student
> from
> (select 
> case 
>     when id%2=0 then id-1
>     else id+1
>     end as id,student
> from Seat)t
> ~~~
>

## 多个子查询（1164）

> 这道题主要是条件比较难拆分，然后比较绕，使用多个子查询可以解决，但需要注意条件
> ~~~mysql
> /*
> 先拿到所有产品的id,再左连接以下表
> 拿到在2019-08-16之前的，最新的产品时间和id
> 然后再通过子查询来拿到最新的价格
> */
> select p1.product_id,ifnull(p2.new_price,10) as price
> from
> (select distinct product_id from Products)p1
> left join
> (select product_id,new_price from Products
> where (product_id,change_date) in
> (select product_id,max(change_date)from Products where change_date<='2019-08-16' group by product_id 
> )) p2
> on p1.product_id=p2.product_id
> ~~~
>

## 累计求和（1204）

> 针对于需要累计一类问题，以下可以做解答，主要是使用窗口函数并配合order by来实现，注意看情况分组（组内操作就分组，整体就不要分组）
>
> ~~~mysql
> with t as (select *,
> sum(weight) over(order by turn) total_weight
> from Queue)
> select person_name
> from
> t
> where
> turn=
> (select max(turn)
> from t
> where total_weight<=1000)
> 
> #通过sum的窗口函数来实现累计求和，并且结合CTE与子查询来实现
> ~~~

## 相同字段处理（1251）

> - 对于连接表时，我们可以会碰到字段相同，当我们需要给连接表取别名，或者是以它为子查询时，我们可以通过给字段取别名的方式来实现
>
> - 我们需要注意，连接表时可以有多个条件
>
> ~~~mysql
> /*
> 先使用CTE来拿到连接表，在这里面，如果有相同字段，我们可以去别名来操作
> 连接条件我们可以写多个，注意一下
> 
> */
> with t as (select p.product_id pid,p.start_date,p.end_date,p.price,u.units from Prices p left join UnitsSold u on p.product_id=u.product_id
> and u.purchase_date between p.start_date and p.end_date
> )
> select t.pid as product_id,
> ifnull(round(sum(t.price*t.units)/sum(t.units),2),0) as average_price
> from 
> t
> group by t.pid
> ~~~
>

## 滑动取一段值（1321）

> 对于需要求一段时间的值，并且还需要多次求，并日期变化，我们可以考虑滑动窗口的方式
>
> ~~~mysql
> /*
> 最简便思路，使用两个窗口函数
> sum()和dense_rank()函数来实现
> sum()函数可以滑动的计算7天的值
> dense_rank()函数可以对其进行天数判断，判断是否是7天
> */
> 
> select visited_on,amount,
> round(amount/7,2) as average_amount
> from 
> (select distinct visited_on,
> sum(amount) over(order by visited_on range interval 6 day preceding) as amount,
> dense_rank() over(order by visited_on) as dn
> from Customer)t
> where t.dn>=7
> 
> /*
> 这个主要是实现一个滑动窗口的方式
> 先通过CTE来得到我们需要的字段并处理
> 然后自连接，对天数进行判断
> 最后分组
> 注意，我们这里一定需要having count(*)=7
> 因为我们之前天数判断里面有0
> 则每天都会有值，只有当数量=7时，才是我们要的值
> */
> 
> with t as (select visited_on,sum(amount) amount from Customer group by visited_on)
> select a.visited_on,
> sum(b.amount) as amount,
> round(avg(b.amount),2) as average_amount
> from t a,
> t b
> where datediff(a.visited_on,b.visited_on) between 0 and 6
> group by a.visited_on
> having count(*)=7
> ~~~

## 多文本拼接成一个单元格（1484）

> 对于有些需要在一行中的一个字段中，需要有多个值，我们可以采用group_concat()聚合函数来实现
>
> ~~~mysql
> /*
> group_concat()函数支持内部排序，并且separator为分隔符
> 作用：分组之后，把每组内多行字段值拼接成一条字符串
> */
> select sell_date,count(distinct product) as num_sold,
> group_concat(distinct product order by product separator ',') as products 
> from Activities
> group by sell_date
> order by sell_date asc;
> ~~~
>

## 正则查找（1517）

> 对于一些需要特定规则才能查找出来的数据，我们可以使用regexp_like()函数
> ~~~mysql
> select user_id,name,mail
> from Users
> where regexp_like(mail,'^[a-zA-Z][0-9a-zA-Z_\\-\\.]*@leetcode\\.com$','c');
> 
> /*
> //表示转义
> 'c'：表示区分大小写
> 大部分匹配python的正则(^[0-9a-zA-Z_\\-\\.]$)(*+?)
> 对于空格直接打个空格就可以
> */
> ~~~

## 字符串函数（1667）

> 对于字符串操作的函数，这里有如下：
>
> - left(str,len)：从左侧截取
> - right(str,len)：从右侧截取
> - substring(str,pos,len)：从任意位置截取
> - upper(str)：将字符串全部变成大写
> - lower(str)：将字符串全部变成小写
> - concat(str1,str2)：将str1与str2连接起来
> - length(str)：获取字符串长度（拓展）
>
> ~~~mysql
> select user_id,concat(upper(left(name,1)),lower(substring(name,2))) as name
> from Users
> order by user_id
> ~~~
>

## 行列转化（1795）

> 对于需要行转列，列转行的题目，一下有针对性的方法
>
> - **行转列：**
>   使用case when/if来操作
> - **列转行：**
>   使用union来操作
>
> ~~~mysql
> /*
> 题解
> */
> select * from 
> (select product_id,'store1' as store,store1 as price from Products
> union 
> select product_id,'store2' as store,store2 as price from Products
> union 
> select product_id,'store3' as store,store3 as price from Products)t
> where t.price is not null
> ~~~
>
> ~~~mysql
> /*
> 拓展，行列转化的操作
> */
> CREATE TABLE score (
>     id INT PRIMARY KEY AUTO_INCREMENT,
>     student_name VARCHAR(20),
>     subject VARCHAR(10),
>     score INT
> );
> INSERT INTO score(student_name,subject,score)
> VALUES
> ('张三','语文',88),('张三','数学',95),('张三','英语',90),
> ('李四','语文',76),('李四','数学',82),('李四','英语',89);
> 
> 
> CREATE TABLE score_col (
>     student_name VARCHAR(20),
>     语文 INT,
>     数学 INT,
>     英语 INT
> );
> INSERT INTO score_col VALUES
> ('张三',88,95,90),
> ('李四',76,82,89);
> 
> select * from score;
> select * from score_col;
> 
> #作行转列
> #思路1：使用case when来写
> select student_name,
> max(case `subject` when'语文' then score end) as 语文,
> max(case `subject` when'数学' then score end) as 数学,
> max(case `subject` when'英语' then score end) as 英语
> from score
> group by student_name;
> 
> #思路2：使用if来写
> select student_name,
> max(if(`subject`='语文',score,null)) as 语文,
> max(if(`subject`='数学',score,null)) as 数学,
> max(if(`subject`='英语',score,null)) as 英语
> from score
> group by student_name
> 
>  
> #列转行
> select student_name,'语文' as subject,语文 as score from score_col
> union 
> select student_name,'数学' as subject,数学 as score from score_col
> union 
> select student_name,'英语' as subject,英语 as score from score_col
> ~~~

## 缺失类（1907）

> 对于有时候，我们只能根据条件拿到一部分分类，但是我们有要全部类时，我们可以使用union的方式来得到全部类，再通过left join的方式连接
>
> ~~~mysql
> select c.category,ifnull(count(t.account_id),0) as accounts_count
> from 
> (select 'Low Salary' as category union
> select 'Average Salary' union
> select 'High Salary')c
> left join
> (select account_id,
> case 
>     when income<20000 then 'Low Salary'
>     when income>50000 then 'High Salary'
>     else 'Average Salary'
>     end as category
> from Accounts)t
> on c.category=t.category
> group by category 
> 
> ~~~
>

## 范围内拿最值比较（3421）

> 对于有时候需要拿分组后的最大值与最小值时，我们可以使用first窗口函数来写
>
> ~~~mysql
> /*
> 先通过first的窗口函数来拿到分组后的最小值与最大值，然后再进行取值即可
> */
> with t as 
> (select student_id,subject,
> first_value(score) 
> over(partition by student_id,subject order by exam_date) as first_score,
> first_value(score) 
> over(partition by student_id,subject order by exam_date desc) as latest_score
> from Scores)
> select * 
> from t 
> where first_score<latest_score
> group by student_id,subject
> order by student_id,subject
> 
> /*
> 或者使用多个窗口函数来写
> */
> with t as 
> (select student_id,subject,score,
> row_number() over(partition by student_id,subject order by exam_date) rn_asc,
> row_number() over(partition by student_id,subject order by exam_date desc) rn_desc,
> count(*) over(partition by student_id,subject) total_cnt
> from Scores)
> 
> select student_id,subject,
> max(if(rn_asc=1,score,null)) first_score,
> max(if(rn_desc=1,score,null)) latest_score
> from t 
> where total_cnt>1
> group by student_id,subject
> having first_score<latest_score
> order by student_id,subject
> ~~~
>

## 递归查找（3482）

> 对于层级关系的题，我们可以使用递归的方式去写
>
> 对于递归的理解，主要是第一层查询锚定，使用union all来递归查询
>
> ~~~mysql
> /*
> 递归1：查询出所有人的层级
> 递归2：查询对应关系
> */
> WITH RECURSIVE 
> -- 递归1：计算每个员工的层级深度
> emp_level AS (
>     SELECT 
>         employee_id,
>         employee_name,
>         salary,
>         1 AS level
>     FROM Employees
>     WHERE manager_id IS NULL
>     
>     UNION ALL
>     
>     SELECT 
>         e.employee_id,
>         e.employee_name,
>         e.salary,
>         el.level + 1 AS level
>     FROM Employees e
>     JOIN emp_level el ON e.manager_id = el.employee_id
> ),
> -- 递归2：生成「管理者-团队成员」全映射（含管理者本人+所有层级下属）
> team_map AS (
>     -- 锚点：每个员工自己是自己团队的第一个成员
>     SELECT 
>         employee_id AS leader_id,
>         employee_id AS member_id,
>         salary AS member_salary
>     FROM Employees
>     
>     UNION ALL
>     
>     -- 递归：把当前成员的下属，归入同一个管理者的团队
>     SELECT 
>         tm.leader_id,
>         e.employee_id,
>         e.salary
>     FROM Employees e
>     JOIN team_map tm ON e.manager_id = tm.member_id
> )
> -- 最终聚合：关联层级信息，按管理者统计团队数据
> SELECT 
>     el.employee_id,
>     el.employee_name,
>     el.level,
>     COUNT(tm.member_id) - 1 AS team_size,
>     SUM(tm.member_salary) AS budget
> FROM emp_level el
> JOIN team_map tm ON el.employee_id = tm.leader_id
> GROUP BY el.employee_id, el.employee_name, el.level
> ORDER BY el.level ASC, budget DESC, el.employee_name ASC;
> ~~~
>

## 日期划分，以周为标准（3611）

> 该题目主要是日期划分比较困难，我们需要引入yearweek函数才能实现，将日期划分成周，并且注意，我们还需要传入yearweek(date,1)->mode=1:以每周的周一为一周的开始
>
> ~~~mysql
> /*
> 通过yearweek函数来对日期进行周期划分，最高函数可以确定该日期是当年的第几个周
> */
> 
> with t1 as
> (select *,yearweek(meeting_date,1) as year_week from meetings),
> t2 as (select employee_id from t1 group by employee_id,year_week having sum(duration_hours)>20 )
> 
> select e.*,count(*) as meeting_heavy_weeks 
> from employees e 
> join t2
> on e.employee_id=t2.employee_id
> group by employee_id
> having count(*)>=2
> order by meeting_heavy_weeks desc,employee_name;
> ~~~
>

## 判断记录顺序重复（3617）

> 这个题主要是思路比较难，同时对于一些处理也难，对于记录顺序重复，需要使用count()，但是不能只用count()对一个字段，还需要增加位；同时这个时间处理也是比较巧妙。整体难度较大
>
> ~~~mysql
> 
> with t as 
> (select s.*,ss.subject,ss.session_date,ss.hours_studied,lag(ss.session_date,1,ss.session_date) over (partition by ss.student_id order by ss.session_date) as next_date,row_number() over(partition by ss.student_id order by ss.session_date) as rn,
> c.subj_num,
> count(1) over(partition by student_id) as total
> from students s 
> join study_sessions ss 
> using(student_id)
> join 
> (select student_id,count(distinct subject) subj_num from study_sessions group by student_id)c
> using(student_id))
> 
> select student_id,student_name,major,max(subj_num) cycle_length,sum(hours_studied) as total_study_hours from t
> group by student_id,student_name,major
> having max(subj_num)>=3
> and max(total)>=max(subj_num)*2
> and sum(if(date_sub(session_date,interval 2 day)<=next_date,1,0))=max(total)
> and count(distinct subject,(rn-1)%subj_num)=max(subj_num)
> order by cycle_length desc,total_study_hours desc;
> ~~~
>

## 作差法求连续xx的题（3832）

~~~mysql
/*
to_days()函数：将日期类型转化成距公元0年（0000-00-00）的总天数，
但是只能转化>=1000-01-01的日期
转化为数值后，通过对row_number()函数进行相减，值相同的则为连续日期(即：连续的天数会放在同一组中)
取出最大、最小时间（为什么可以直接取呢？主要是因为我们按user_id,action,gb分组了，只有这三个相同才会分在同一个组中）
再一个窗口函数，主要是计算序列长度的大小排序，从大到小（这样我们就可以直接拿到最长的序列）

总结：1.作差法求连续XX思路得牢记
	 2.对于有时候我们可以通过分组去解决很多问题（所以，注意分组字段得选取）
*/
with t as 
(select user_id,action,action_date,
(to_days(action_date)-row_number() over(partition by user_id order by action_date)) as gb
from activity
),
t1 as 
(select user_id,action,
min(action_date) as start_date,
max(action_date) as end_date,
count(1) as streak_length,
row_number() over(partition by user_id order by count(1) desc) rn
from t
group by user_id,action,gb)

select user_id,action,streak_length,start_date ,end_date 
from t1
where rn=1 and streak_length>=5
order by streak_length desc,user_id;
~~~

