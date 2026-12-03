# 0881. 救生艇

> Boats to Save People · [力扣原题](https://leetcode.cn/problems/boats-to-save-people/description/)

| 难度 | 标签 | 语言 | 运行时 | 内存 | 通过时间 |
|---|---|---|---|---|---|
| MEDIUM | 贪心/数组/双指针/排序/Tim 排序 | java | 16 ms | 53.9 MB | 2025-10-15 21:13 |

## 题目描述

给定数组 `people` 。`people[i]`表示第 `i`^ ^个人的体重 ，**船的数量不限**，每艘船可以承载的最大重量为 `limit`。

每艘船最多可同时载两人，但条件是这些人的重量之和最多为 `limit`。

返回 *承载所有人所需的最小船数* 。

 

**示例 1：**

```
输入：people = [1,2], limit = 3
输出：1
解释：1 艘船载 (1, 2)
```

**示例 2：**

```
输入：people = [3,2,2,1], limit = 3
输出：3
解释：3 艘船分别载 (1, 2), (2) 和 (3)
```

**示例 3：**

```
输入：people = [3,5,3,4], limit = 5
输出：4
解释：4 艘船分别载 (3), (3), (4), (5)
```

 

**提示：**

	- `1 <= people.length <= 5 * 10^4^`
	- `1 <= people[i] <= limit <= 3 * 10^4^`

## 我的解法

代码见 [`solution.java`](./solution.java)，笔记见 [`notes.md`](./notes.md)。
