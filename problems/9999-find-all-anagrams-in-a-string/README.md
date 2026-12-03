# 9999. 找到字符串中所有字母异位词

> Find All Anagrams in a String · [力扣原题](https://leetcode.cn/problems/find-all-anagrams-in-a-string/description/)

| 难度 | 标签 | 语言 | 运行时 | 内存 | 通过时间 |
|---|---|---|---|---|---|
| MEDIUM | 哈希表/字符串/滑动窗口 | java | 9 ms | 45.9 MB | 2026-12-02 15:11 |

## 题目描述

给定两个字符串 `s` 和 `p`，找到 `s`** **中所有 `p`** **的 **异位词 **的子串，返回这些子串的起始索引。不考虑答案输出的顺序。

 

**示例 1:**

```
输入: s = "cbaebabacd", p = "abc"
输出: [0,6]
解释:
起始索引等于 0 的子串是 "cba", 它是 "abc" 的异位词。
起始索引等于 6 的子串是 "bac", 它是 "abc" 的异位词。
```

** 示例 2:**

```
输入: s = "abab", p = "ab"
输出: [0,1,2]
解释:
起始索引等于 0 的子串是 "ab", 它是 "ab" 的异位词。
起始索引等于 1 的子串是 "ba", 它是 "ab" 的异位词。
起始索引等于 2 的子串是 "ab", 它是 "ab" 的异位词。
```

 

**提示:**

	- `1 <= s.length, p.length <= 3 * 10^4^`
	- `s` 和 `p` 仅包含小写字母

## 我的解法

代码见 [`solution.java`](./solution.java)，笔记见 [`notes.md`](./notes.md)。
